# YuantouShop Public Price Feed, Turnkey Sub-Store & AI Subscription Wholesale API

> **AI源头直充铺（[yuantoushop.com](https://yuantoushop.com)）公开实时比价 JSON 接口、¥99 一键独立分站（20国语言+白标激活站）与海外 Bulk USDT 批发对接文档**

[![Live Storefront](https://img.shields.io/badge/Storefront-yuantoushop.com-2563eb)](https://yuantoushop.com)
[![Public Products API](https://img.shields.io/badge/API-%2Fapi%2Fproducts-16a34a)](https://yuantoushop.com/api/products)
[![bigejia.v1 Feed](https://img.shields.io/badge/Feed-bigejia.v1-0f172a)](https://yuantoushop.com/bigejia.json)
[![White-Label Activator](https://img.shields.io/badge/Activator-%2Fredeem-7c3aed)](https://yuantoushop.com/redeem)

---

## English Overview (Global Resellers, Sub-Stores & Bulk Buyers)

**[YuantouShop](https://yuantoushop.com)** is an automated 24/7 wholesale storefront and white-label sub-store platform for AI subscriptions and developer accounts (**72 live SKUs**, 10-minute automated real-time stock sync, **20 global languages**, **0% fee USDT** on BEP20 / Polygon / TRC20, plus Alipay):

- **ChatGPT Plus Official Regional Top-Up CDK (30d sub warranty)**: ¥110 (~$15.2 USD) — [Item #1000038](https://yuantoushop.com/item/1000038)
- **ChatGPT Plus Global iOS Top-Up CDK (any region/Gmail)**: ¥126 (~$17.4 USD) — [Item #1000037](https://yuantoushop.com/item/1000037)
- **ChatGPT Plus 1-Month Private Ready Account (30d full warranty)**: ¥76 (~$10.5 USD) — [Item #1000032](https://yuantoushop.com/item/1000032)
- **ChatGPT Pro 5X ($100) / 20X ($200) / 50X ($500) Top-Up CDK**: ¥598 / ¥988 / ¥3078
- **OpenAI Codex 250 / 500 / 1000 / 2000 / 2500 Credits CDK**: ¥79 / ¥148 / ¥288 / ¥558 / ¥698
- **Google Veo3 / Flow AI 45K Video Credits Account (25d warranty)**: ¥68 (~$9.40 USD) — [Item #1000080](https://yuantoushop.com/item/1000080)
- **Gemini Pro / Ultra 5X Official Top-Up CDK & Ultra 20X Dedicated Slots**: ¥148 / ¥688 / from ¥248
- **Claude Pro Top-Up**: ¥138 | **Claude API $100 / $500 Keys (30d full warranty)**: ¥25 / ¥68

### Turnkey Independent Sub-Store (¥99 Lifetime · Instant Auto-Launch)

Launch your own branded AI subscription storefront in 1 minute at [yuantoushop.com/user/group/index](https://yuantoushop.com/user/group/index):
- **Zero inventory & zero manual approval wait**: auto-activates immediately after upgrade with a free HTTPS subdomain (`https://your-slug.yuantoushop.com`) + custom domain binding (CNAME / Cloudflare NS).
- **20 global languages + 100% white-label `/redeem` activator**: zero upstream branding exposed to your end buyers.
- **Automatic spread profit even at 0% markup**: automatically earn `Retail − Wholesale` on every order (or add custom markups, list your own products, and recruit sub-resellers).

### B2B Reseller Purchase API & White-Label Activator API

Integrating into a B2B key platform or building your own branded ChatGPT activator? Read our complete integration spec:
- **[`RESELLER_API.md`](./RESELLER_API.md)** — Full REST documentation for:
  - **Reseller Purchase API** (`POST /api/v1/store`): check balance (`connect`), tier catalog (`items`), live quote (`valuation`), instant idempotent CDK purchase (`trade`), and order query (`query` / `queryByRequest`).
  - **White-Label Activator API** (`POST /api/v1/activator/{verify,submit,order,query}`): fully automated JSON endpoints to verify CDKs, submit ChatGPT session activation, and poll activation status inside your own platform.

### Live Zero-Auth Public JSON Endpoints (No Anti-Bot / CORS Enabled)

| Endpoint | Format | Notes |
| :--- | :--- | :--- |
| `GET https://yuantoushop.com/api/products` | `publicProductsApi` (PriceAI compatible) | Direct `products[]` with `id`, `name`, `price`, `stock`, `url`, `tags` |
| `GET https://yuantoushop.com/api/public/catalog` | Full structured JSON | Add `?inStock=1` for in-stock items only; 30s cache |
| `GET https://yuantoushop.com/api/v1/public/products` | `public-products-v1` (Dujiao-Next) | Paginated feed + `/api/v1/public/products/{slug}` + `/api/v1/public/config` |
| `GET https://yuantoushop.com/bigejia.json` | Standard `bigejia.v1` JSON | Ready for Chinese AI price comparison aggregators |
| `GET https://yuantoushop.com/sitemap.xml` | XML Sitemap | All 108 live product, help & guide URLs |
| `https://yuantoushop.com/redeem` | Self-Service CDK Activator | 20-language white-label top-up portal |
| `https://yuantoushop.com/2FA.html` | Offline TOTP Tool | Free browser-only 2FA code generator (zero upload) |

### Quick Start (Fetch Live Prices & Stock)

```bash
# Python 3 (zero dependencies)
python3 scripts/fetch_catalog.py --in-stock --query "ChatGPT"

# Node.js 18+ (bigejia.v1 feed)
node scripts/fetch_bigejia.mjs
```

---

## 中文说明（¥99 一键独立分站 / 同行批发 / 比价站对接）

- **全站 72 款 AI 现货 24H 自动发货**，每 10 分钟自动校准全站真实库存与 VIP 底价，杜绝幽灵库存。
- **¥99 限时开通 AI 代理 = 1 分钟免审核秒开独立分站**：0 囤货一键无痕代发，免费送 HTTPS 二级域名 + 支持绑定自有独立域名，内置 **20 国语言**与**自研白标激活站 `/redeem`** 零第三方品牌露出保护代理客户关系，支持自营商品与二级分销（[立即开店](https://yuantoushop.com/user/group/index)）。
- **比价站 / AI 导购 / MCP 收录友好**：全站 `/api/products`、`/api/public/catalog`、`/api/v1/public/products` 与 `/bigejia.json` 零防爬、直接 `HTTP 200` 放行 `curl` / `python-requests` / `httpx`。
- **官方联系**：Email `support@yuantoushop.com` ｜ 站内在线客服 [yuantoushop.com](https://yuantoushop.com)
- **完整中英教程与分站开店指南**：[https://yuantoushop.com/blog](https://yuantoushop.com/blog)
