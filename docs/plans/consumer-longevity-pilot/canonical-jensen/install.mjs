import {connect, install} from "./graph.mjs";
const graph = connect();
try { console.log(JSON.stringify(await install(graph), null, 2)); }
finally { await graph.close(); }
