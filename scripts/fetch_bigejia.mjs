#!/usr/bin/env node
// Fetch live bigejia.v1 price feed from https://yuantoushop.com/bigejia.json
const res = await fetch("https://yuantoushop.com/bigejia.json", {
  headers: { Accept: "application/json" },
});
if (!res.ok) throw new Error(`HTTP ${res.status}`);
const feed = await res.json();
const inStock = (feed.items || []).filter((i) => i.status === "in_stock");
console.log(`${feed.name} (${feed.format}) — ${inStock.length}/${feed.items.length} in stock`);
for (const item of inStock.slice(0, 20)) {
  console.log(`#${item.id} | ¥${item.price} | stk=${item.stock} | ${item.title} (${item.url})`);
}
