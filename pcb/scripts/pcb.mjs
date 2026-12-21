import { spawnSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { parseArgs } from 'node:util';

// This function runs inside the selected JLCEDA editor, via either CLI or MCP.
async function runPcb(eda, action, options) {
  const { pcb, plan, dir, rev, net, id, job } = options;
  const current = () => eda.dmt_SelectControl.getCurrentDocumentInfo();
  const doc = await current();
  if (action === 'erc') {
    if (doc?.documentType !== 1) throw new Error('Focus the schematic page first.');
    const passed = await eda.sch_Drc.check(true, false, false);
    return { page: doc.uuid, passed, issues: passed ? [] : await eda.sch_Drc.check(true, false, true) };
  }

  function requireBoard(active) {
    if (active?.documentType !== 3 || !pcb || active.uuid !== pcb) {
      throw new Error('Focus the requested PCB and use the UUID from inspect.');
    }
  }

  if (action === 'inspect') {
    if (doc?.documentType !== 3) throw new Error('Focus the PCB first.');
    const board = await eda.dmt_Pcb.getCurrentPcbInfo();
    const result = { pcb: doc.uuid, project: doc.parentProjectUuid, name: board.name, unit: 'mil' };
    if (id) {
      const pads = await eda.pcb_PrimitiveComponent.getAllPinsByPrimitiveId(id);
      result.pads = pads.map(p => ({
        number: p.getState_PadNumber(), net: p.getState_Net(), layer: p.getState_Layer(),
        x: p.getState_X(), y: p.getState_Y()
      }));
    } else if (net) {
      result.net = net;
      result.traces = (await eda.pcb_PrimitiveLine.getAll(net)).map(line => ({
        id: line.getState_PrimitiveId(), layer: line.getState_Layer(), width: line.getState_LineWidth(),
        from: [line.getState_StartX(), line.getState_StartY()], to: [line.getState_EndX(), line.getState_EndY()]
      }));
      result.vias = (await eda.pcb_PrimitiveVia.getAll(net)).map(via => ({
        id: via.getState_PrimitiveId(), x: via.getState_X(), y: via.getState_Y()
      }));
    } else {
      result.components = (await eda.pcb_PrimitiveComponent.getAll()).map(c => ({
        id: c.getState_PrimitiveId(), ref: c.getState_Designator(), locked: c.getState_PrimitiveLock(),
        layer: c.getState_Layer(), x: c.getState_X(), y: c.getState_Y(), rotation: c.getState_Rotation()
      }));
      result.nets = await eda.pcb_Net.getAllNetsName();
    }
    return result;
  }

  requireBoard(doc);
  const design = eda.pcb_Document;
  if (action === 'import') {
    const imported = await design.importChanges(undefined, true);
    return { pcb, imported, saved: imported && await design.save() };
  }
  if (action === 'apply') {
    const polygon = points => eda.pcb_MathPolygon.createPolygon(
      points[0].concat('L', points.slice(1).flat(), points[0])
    );
    const edited = [];
    const record = primitive => edited.push(primitive.getState_PrimitiveId());
    const { groupId } = await design.beginCommandGroup('PCB layout');
    try {
      if (plan.outline) {
        const { points, width } = plan.outline;
        record(await eda.pcb_PrimitivePolyline.create('', 11, polygon(points), width, false));
      }
      for (const { id, x, y, rotation } of plan.placements ?? []) {
        record(await eda.pcb_PrimitiveComponent.modify(id, { x, y, rotation }));
      }
      for (const { net, layer, from, to, width } of plan.traces ?? []) {
        record(await eda.pcb_PrimitiveLine.create(net, layer, from[0], from[1], to[0], to[1], width, false));
      }
      for (const { net, x, y, hole, diameter } of plan.vias ?? []) {
        record(await eda.pcb_PrimitiveVia.create(net, x, y, hole, diameter));
      }
      for (const { net, layer, points, name, priority, width } of plan.pours ?? []) {
        record(await eda.pcb_PrimitivePour.create(net, layer, polygon(points), 'solid', false, name, priority, width));
      }
      if (!await design.commitCommandGroup(groupId)) throw new Error('Layout commit failed.');
    } catch (error) {
      await design.rollbackCommandGroup(groupId);
      throw error;
    }
    return { pcb, edited, saved: await design.save() };
  }
  if (action === 'route') {
    const engineConfig = plan.engineConfig;
    engineConfig.keepExisting = true;
    const { jobId } = await design.startAutoRouting({ optimization: 2, engineConfig });
    return { pcb, jobId };
  }
  if (action === 'status') return { pcb, route: await design.getAutoJobStatus(job) };
  if (action === 'finish') {
    const pours = await eda.pcb_PrimitivePour.rebuildAllCopperRegions();
    return { pcb, rebuilt: pours.length, saved: await design.save() };
  }

  const passed = await eda.pcb_Drc.check(true, false, false);
  if (passed !== true) return { pcb, passed: false, issues: await eda.pcb_Drc.checkDetailed() };
  if (action === 'review') {
    return {
      pcb, passed, classes: await eda.pcb_Drc.getAllNetClasses(),
      pairs: await eda.pcb_Drc.getAllDifferentialPairs()
    };
  }
  requireBoard(await current());
  const fab = eda.pcb_ManufactureData;
  if (action === 'export') {
    const files = [];
    async function write(file) {
      if (!file?.size || !await eda.sys_FileSystem.saveFileToFileSystem(dir, file)) {
        throw new Error('Export failed for ' + (file?.name ?? rev) + ' in ' + dir);
      }
      files.push({ name: file.name, bytes: file.size });
    }
    await write(await fab.getGerberFile(rev + '-Gerber'));
    await write(await fab.getBomFile(rev + '-BOM', 'xlsx'));
    await write(await fab.getPickAndPlaceFile(rev + '-PnP', 'csv'));
    return { pcb, passed, rev, dir, files };
  }
  if (action === 'order') {
    if (options['confirm-upload'] !== pcb) throw new Error('Upload approval must name this PCB UUID.');
    const url = await fab.getPcbOrderUrl();
    if (!url) throw new Error('JLCEDA returned no PCB order page.');
    eda.sys_Window.open(url, '_blank');
    return { pcb, passed, page: 'open-requested' };
  }
}

const usage = `node pcb.mjs ACTION (--session ID | --mcp) [OPTIONS]
  erc                                 Check the focused schematic
  inspect [--id COMPONENT | --net NET] Read the focused PCB, pads or copper
  All actions below require --pcb UUID from inspect
  import                              Import all changes from the linked schematic
  apply --plan FILE                   Apply JSON outline, placements, traces, vias and pours
  route --plan FILE                   Start native routing with JSON engineConfig
  status --job ID                     Read routing job state
  finish                              Rebuild pours and save the board
  review                              Run strict DRC and return findings or net constraints
  export --dir PATH --rev NAME        Write Gerber, BOM and pick-and-place to a project directory
  order --confirm-upload UUID         Generate order data and open the PCB order page
  --mcp                               Print the editor body for native MCP invoke without running it

apply plan fields (all optional, mil and degrees)
  outline     Object with points and width. Supply an open list of [x,y] pairs.
  placements  Array of objects with id, x, y, rotation. Use primitive IDs from inspect.
  traces      Array of objects with net, layer, from [x,y], to [x,y], width.
  vias        Array of objects with net, x, y, hole, diameter.
  pours       Array of objects with net, layer, points, name, priority, width.
  The tool closes polygons. New geometry is appended on every apply.
route plan
  Supply engineConfig per IPCB_AutoRouteEngineConfig. The tool sets keepExisting to true.`;

function main() {
  const string = { type: 'string' };
  const { values, positionals } = parseArgs({
    allowPositionals: true,
    options: {
      session: string, mcp: { type: 'boolean' }, help: { type: 'boolean' },
      pcb: string, plan: string, id: string, net: string, job: string, dir: string, rev: string,
      'confirm-upload': string
    }
  });
  const [action] = positionals;
  if (values.help || !action) return console.log(usage);
  const required = {
    erc: [], inspect: [], import: ['pcb'], apply: ['pcb', 'plan'], route: ['pcb', 'plan'],
    status: ['pcb', 'job'], finish: ['pcb'], review: ['pcb'], export: ['pcb', 'dir', 'rev'],
    order: ['pcb', 'confirm-upload']
  };
  if (positionals.length !== 1 || !Object.hasOwn(required, action) ||
      Boolean(values.session) === Boolean(values.mcp) || required[action].some(key => !values[key])) {
    throw new Error(usage);
  }
  const options = Object.fromEntries(required[action].map(key => [key, values[key]]));
  if (action === 'inspect') Object.assign(options, { id: values.id, net: values.net });
  if (options.plan) options.plan = JSON.parse(readFileSync(options.plan, 'utf8'));
  if (options.dir) options.dir = options.dir.replaceAll('\\', '/').replace(/\/?$/, '/');
  const code = 'return await (' + runPcb.toString() + ')(eda, ' + JSON.stringify(action) +
    ', ' + JSON.stringify(options) + ');';
  if (values.mcp) return console.log(code);

  const result = spawnSync('lceda-pro', ['invoke', '--session', values.session, '--code-file', '-'], {
    input: code, encoding: 'utf8', stdio: ['pipe', 'pipe', 'inherit'], maxBuffer: 32 * 1024 * 1024
  });
  if (result.error) throw result.error;
  if (result.status !== 0) throw new Error(result.stdout || 'JLCEDA invoke failed.');
  const reply = JSON.parse(result.stdout);
  if (!reply.ok) throw new Error(result.stdout);
  const value = reply.value;
  console.log(JSON.stringify(value, null, 2));
  if (value.passed === false || value.saved === false) process.exitCode = 1;
}

try {
  main();
} catch (error) {
  console.error(error.message);
  process.exitCode = 1;
}
