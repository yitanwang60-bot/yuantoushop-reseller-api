# YuantouShop B2B Reseller Purchase API & White-Label Activator API

> **Production Integration Guide for B2B Platforms, Resellers & Automated Key Stores**  
> Base URL: `https://yuantoushop.com`  
> Support & Onboarding: Email: `support@yuantoushop.com` · Live Support: [yuantoushop.com](https://yuantoushop.com)

---

## 1. Authentication & Onboarding

1. Register a free account on **[https://yuantoushop.com](https://yuantoushop.com)** and email `support@yuantoushop.com` (or use on-site live support) with your account email to activate **B2B Agent / Partner tier** wholesale pricing.
2. Top up your member balance (0% fee USDT on BEP20 / Polygon / TRC20).
3. Generate your API token in **Account Center -> API Authorization** (or via `POST /api/member/api-grant`).
   - Enable **Spend permission** (`spend: true`) to place automated orders via `/api/v1/store`.
   - Token format: `store_<64 hex characters>` (70 chars total, valid 90 days, rotatable anytime).
4. Send the token on **both** the Reseller Purchase API and the White-Label Activator API:

```http
Authorization: Bearer store_<your_64_hex_token>
Content-Type: application/json
```

> **Security**: Always call these APIs from your backend server over HTTPS. Never expose your `store_*` token, CDK codes, or customer ChatGPT sessions in browser-side code or URLs.

---

## 2. Reseller Purchase API (`POST /api/v1/store`)

All Purchase API operations use `POST https://yuantoushop.com/api/v1/store` with a JSON body containing `"action"`.

### 2.1 Check Connection & Balance (`connect`)

```bash
curl -sS -X POST https://yuantoushop.com/api/v1/store \
  -H "Authorization: Bearer $YUANTOU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"action":"connect"}'
```

Response (`200 OK`):
```json
{
  "shop": "main",
  "name": "AI源头直充铺 · 全网底价批发",
  "balanceCents": 150000,
  "spend": true
}
```
(`balanceCents` is in CNY cents — e.g. `150000` = `¥1500.00 CNY`.)

### 2.2 List Catalog with Your Wholesale Tier Pricing (`items` / `item`)

```bash
# All listed products (prices reflect your Agent/Partner tier automatically)
curl -sS -X POST https://yuantoushop.com/api/v1/store \
  -H "Authorization: Bearer $YUANTOU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"action":"items"}'

# Single product (e.g., 1000038 = ChatGPT Plus 1M Card Top-Up CDK)
curl -sS -X POST https://yuantoushop.com/api/v1/store \
  -H "Authorization: Bearer $YUANTOU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"action":"item","product":1000038}'
```

### 2.3 Quote Stock & Exact Order Total (`valuation`)

Always quote before placing a trade to verify live stock and the exact `totalCents` required by `trade`:

```bash
curl -sS -X POST https://yuantoushop.com/api/v1/store \
  -H "Authorization: Bearer $YUANTOU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"action":"valuation","product":1000038,"sku":0,"qty":1}'
```

Response (`200 OK`):
```json
{
  "stock": 154,
  "available": true,
  "unitCents": 10800,
  "totalCents": 10800
}
```

### 2.4 Place Instant Idempotent Order (`trade`)

Deducts `cents` (must match `totalCents` from `valuation`) from your member balance, delivers immediately, and returns the CDK code(s).

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `action` | string | Yes | `"trade"` |
| `product` | integer | Yes | Product ID (e.g. `1000038`) |
| `sku` | integer | Yes | 0-indexed variant index (usually `0`) |
| `qty` | integer | Yes | Quantity (`1`–`9999`) |
| `cents` | integer | Yes | Exact expected `totalCents` in CNY cents (protects against price drift) |
| `request` | string | Yes | Unique idempotency key: 16–70 chars matching `^[A-Za-z0-9_-]{16,70}$` |
| `contact` | string | No | Optional buyer label / email (required only for email-invite seat SKUs) |

```bash
curl -sS -X POST https://yuantoushop.com/api/v1/store \
  -H "Authorization: Bearer $YUANTOU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "action": "trade",
    "product": 1000038,
    "sku": 0,
    "qty": 1,
    "cents": 10800,
    "request": "letskeys_ord_20261208_00001"
  }'
```

Response (`200 OK`):
```json
{
  "order": "ZHW-8F4C1A2B9D3E4F5A6B7C8D9E0F1A2B3C",
  "status": "fulfilled",
  "product": 1000038,
  "qty": 1,
  "paidCents": 10800,
  "refundedCents": 0,
  "deliveredAt": 1796719200,
  "codes": ["YOUR-DELIVERED-CDK-CODE"],
  "activatorApi": "/api/v1/activator"
}
```

> **Idempotency**: Replaying the same `request` key with identical parameters returns the original order and codes without double-charging. If a network timeout occurs, call `queryByRequest` first.

### 2.5 Query Existing Orders (`query` / `queryByRequest`)

```bash
# By YuantouShop order ID
curl -sS -X POST https://yuantoushop.com/api/v1/store \
  -H "Authorization: Bearer $YUANTOU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"action":"query","order":"ZHW-8F4C1A2B9D3E4F5A6B7C8D9E0F1A2B3C"}'

# By your original idempotency request key
curl -sS -X POST https://yuantoushop.com/api/v1/store \
  -H "Authorization: Bearer $YUANTOU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"action":"queryByRequest","request":"letskeys_ord_20261208_00001"}'
```

---

## 3. White-Label Activator API (`POST /api/v1/activator/*`)

Build your own 100% white-label self-activation UI directly inside your platform for Card Top-Up CDKs (`plus`, `go`, `pro5`, `pro20`, `pro25`, `codex`, etc.).

- **Auth**: Same `Authorization: Bearer store_<token>` header.
- **Format**: `POST` with `Content-Type: application/json`, max body `128 KiB`.
- **Rate Limits**: Up to `100` requests/min per API token; respect `429` + `Retry-After` header. Poll every **5–10 seconds**.
- **Envelope**:
  - Success: `{ "ok": true, "data": { ... } }` (`ok: true` means the API call succeeded; always read `data.status` or `data.state` for activation outcome!)
  - Error: `{ "ok": false, "error": { "code": "...", "message": "..." } }`

### 3.1 Verify CDK (`POST /api/v1/activator/verify`)

Read-only check confirming the CDK is valid and returning its bound plan (`productId`) and `creditQuantity` (for Codex). Does not redeem or deduct anything.

```bash
curl -sS -X POST https://yuantoushop.com/api/v1/activator/verify \
  -H "Authorization: Bearer $YUANTOU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"code":"YOUR-DELIVERED-CDK-CODE"}'
```

Response (`200 OK`):
```json
{
  "ok": true,
  "data": {
    "productId": "plus",
    "remainingUses": 1,
    "state": "available"
  }
}
```

### 3.2 Submit Activation (`POST /api/v1/activator/submit`)

Submits a real top-up job for a target ChatGPT account using the customer's full session JSON (from `https://chatgpt.com/api/auth/session`).

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `code` | string | Yes | Full CDK code (trimmed & uppercased automatically) |
| `request_id` | string | Yes | Unique fixed idempotency ID: 8–96 chars matching `^[A-Za-z0-9][A-Za-z0-9._:-]{7,95}$`. **Persist before calling `submit`!** |
| `session` | object | Yes | Complete JSON object from `https://chatgpt.com/api/auth/session` (must include `user.email`, `accessToken`, `sessionToken`; keep all extra fields intact) |

```bash
curl -sS --max-time 120 -X POST https://yuantoushop.com/api/v1/activator/submit \
  -H "Authorization: Bearer $YUANTOU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "code": "YOUR-DELIVERED-CDK-CODE",
    "request_id": "act-letskeys-20261208-00001",
    "session": {
      "user": { "email": "customer@example.com" },
      "accessToken": "<full_access_token>",
      "sessionToken": "<full_session_token>"
    }
  }'
```

Response (`200 OK` or `202 Accepted`):
```json
{
  "ok": true,
  "request_id": "act-letskeys-20261208-00001",
  "idempotent_replay": false,
  "data": {
    "status": "processing",
    "plan_type": "plus",
    "awaiting_card": true,
    "manual_review": false,
    "voucher_reusable": false,
    "polling_required": true,
    "message": "..."
  }
}
```

### 3.3 Poll Activation Result (`POST /api/v1/activator/order`)

Poll every **5–10 seconds** with the original `code` and `request_id` until a terminal state (`success` or `failed`) is reached:

```bash
curl -sS -X POST https://yuantoushop.com/api/v1/activator/order \
  -H "Authorization: Bearer $YUANTOU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "code": "YOUR-DELIVERED-CDK-CODE",
    "request_id": "act-letskeys-20261208-00001"
  }'
```

Success response (`200 OK`):
```json
{
  "ok": true,
  "request_id": "act-letskeys-20261208-00001",
  "idempotent_replay": true,
  "data": {
    "status": "success",
    "plan_type": "plus",
    "email": "customer@example.com",
    "manual_review": false,
    "awaiting_card": false,
    "voucher_reusable": false,
    "completed_at": "2026-12-08T08:30:00Z",
    "polling_required": false,
    "message": ""
  }
}
```

### 3.4 Query Current CDK State (`POST /api/v1/activator/query`)

Checks whether a CDK is currently `available`, `processing`, or `used` (and if redeemed, shows masked/recorded `redemption.email`, `plan_type`, and `time`):

```bash
curl -sS -X POST https://yuantoushop.com/api/v1/activator/query \
  -H "Authorization: Bearer $YUANTOU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"code":"YOUR-DELIVERED-CDK-CODE"}'
```

### 3.5 Activation Status Handling Rules

| `data.status` | Meaning | Required Client Behavior |
| :--- | :--- | :--- |
| `accepting` | Submission accepted and queued (often HTTP `202`) | Keep original `code` + `request_id`; poll `/order`. |
| `pending` / `processing` | Activation in progress | Keep polling `/order` every 5–10s. Do **not** change `request_id`. |
| `success` | Confirmed activated | Mark order complete (`data.completed_at` is UTC ISO-8601). |
| `failed` | Attempt failed | Show `data.message` / `data.failure_hint`. **Only** if `data.voucher_reusable === true`, ask customer to refresh session and retry with a **new** `request_id`. |
| `unknown` | Awaiting settlement verification | Keep polling while `polling_required: true`; never auto-issue a replacement key. |

> **Timeout / 5xx Safety**: If `submit` times out or returns `503`, **never** immediately generate a new `request_id`. Poll `/api/v1/activator/order` with the original `(code, request_id)` first. Only if `/order` returns `404 ORDER_NOT_FOUND` should you replay `submit` with the exact same `code`, `request_id`, and `session`.
