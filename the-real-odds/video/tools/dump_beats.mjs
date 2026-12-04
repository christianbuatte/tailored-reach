const ep = process.env.EP || '01';
const {BEATS} = await import(`../src/ep${ep}/timeline.js`);
console.log(JSON.stringify(BEATS.map((b) => b.text)));
