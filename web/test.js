"use strict";
const assert=require("node:assert/strict"),{spawnSync}=require("node:child_process"),path=require("node:path"),{catalog,trace}=require("./engine.js");
const cases=catalog.map(c=>({id:c.id,input:c.input}));
const add=(id,input)=>cases.push({id,input});
add("binary_search",{values:[],target:1});add("binary_search",{values:[1,2,2,3],target:2});add("binary_search",{values:[1,3],target:2});
add("two_sum",{values:[3,3],target:6});add("two_sum",{values:[3],target:6});add("merge_intervals",{intervals:[]});add("merge_intervals",{intervals:[[3,5],[1,3],[8,9]]});add("merge_intervals",{intervals:[[2,1]]});
add("max_subarray",{values:[]});add("max_subarray",{values:[-5,-2,-9]});add("coin_change",{coins:[2],amount:3});add("coin_change",{coins:[],amount:0});add("coin_change",{coins:[0],amount:5});
add("grid_distance",{grid:[[0,1,0]],start:[0,0],end:[0,2]});add("grid_distance",{grid:[[0],[0,1]],start:[0,0],end:[1,0]});add("grid_distance",{grid:[[0]],start:[0,0],end:[0,0]});
add("dijkstra",{graph:{a:[["b",-1]]},source:"a"});add("dijkstra",{graph:{a:[["b",5],["c",1]],c:[["b",1]]},source:"a"});
add("matrix_multiply",{a:[[1,2]],b:[[1]]});add("matrix_multiply",{a:[[1,2],[3,4]],b:[[5],[6]]});
let seed=42;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
for(let i=0;i<100;i++){const a=Array.from({length:1+rand(15)},()=>rand(21)-10);add("max_subarray",{values:a});add("two_sum",{values:a,target:rand(31)-15});add("binary_search",{values:[...a].sort((a,b)=>a-b),target:rand(21)-10})}
const p=spawnSync(process.env.PYTHON||"python",[path.join(__dirname,"python_reference.py")],{input:JSON.stringify(cases),encoding:"utf8"});assert.equal(p.status,0,p.stderr||String(p.error));const refs=JSON.parse(p.stdout);for(let i=0;i<cases.length;i++){const {id,input}=cases[i];if(refs[i].error){assert.throws(()=>trace(id,input));continue}const t=trace(id,input);assert.deepEqual(t.result,refs[i].result,id+" "+JSON.stringify(input));assert.ok(t.steps.length>=2);assert.deepEqual(t.steps.at(-1).state.result,t.result)}
assert.throws(()=>trace("binary_search",{values:[3,1],target:1}));assert.throws(()=>trace("coin_change",{coins:[1],amount:101}));console.log(cases.length+" Python/JavaScript result comparisons passed, including expected errors; browser input bounds verified");
