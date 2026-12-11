# Ronde — arisan, on-chain

**Rotating savings circles (arisan / ROSCA) where the pot, the draw, and
everyone's payment record live in a Gno realm — not in an organiser's
notebook.**

Entry for the **Gnome Tavern Hackathon** by Gno.land (DoraHacks,
deadline 18 Dec 2026 01:00 UTC). Unofficial project; not affiliated
with Gno.land or DoraHacks. The name has no "Gno" prefix, per the rules.

## Why

Arisan is how millions of Indonesians save: a circle of friends each
puts the same amount in every round, one member takes the whole pot,
repeat until everyone has taken it once. It runs on trust. The
organiser holds the cash, the draw is a folded paper in a bowl, and
the member who wins early and stops paying leaves no record — just
friends eating the loss.

Ronde keeps the ritual, removes the notebook:

- **The pot is escrowed by the realm**, never held by the organiser.
- **The draw is auditable**: `sha256(circleID|round|deadline|paidCount|members)`
  modulo eligible members. Anyone can recompute it from public state;
  nobody can hand-pick the winner.
- **Payment reputation is permanent and portable**: rounds paid,
  rounds missed (strikes), pots won, reliability % — per address,
  across every circle, forever.
- **Deadlines enforce themselves**: if a round expires with payments
  missing, anyone can close it. The winner gets what was collected;
  non-payers get a public strike. No chasing, no group-chat drama.

## How it works

| Function | Who | What |
|---|---|---|
| `CreateCircle(name, contribution, maxMembers, roundMinutes)` | anyone | Opens a circle; caller is organiser + member #1. Contribution in ugnot (1 GNOT = 1,000,000 ugnot), members 3–50, round 1 min–365 days. |
| `Join(circleID)` | anyone | Join while open, once per address. |
| `Start(circleID)` | organiser | Starts round 1 (min 3 members). Rounds = members, so everyone wins exactly once. |
| `Pay(circleID)` | member | Attach **exactly** the contribution. The last payment triggers the draw and pays the pot in the same transaction. |
| `CloseRound(circleID)` | anyone | After the deadline: draw + pay what was collected, strike non-payers. |
| `Cancel(circleID)` | organiser | Only before start, when no money has moved. |

Views (gnoweb): home lists circles; `:circle/<id>` shows members,
who paid, who won, strikes, results; `:member/<address>` shows a
reputation; `:help` explains the rules in plain language.

### Money-safety rules in the code

- Exact contributions only — over/underpayment panics.
- Only direct user calls (`IsUserCall`) may pay, so `OriginSend`
  always describes coins that really landed at the realm.
- State is fully updated before any coin moves (CEI).
- The realm only ever sends a pot it has already collected.
- Overflow caps on contribution, members, and round length.
- User strings are sanitized before rendering.

### Honest limitations

- The draw is deterministic, not a VRF. The organiser cannot choose
  the winner, but payment timing influences seed inputs. Fine for
  friendly circles; adversarial pots want a VRF.
- A member who wins early and stops paying cannot be forced to pay.
  They get strikes and later pots shrink — the real arisan risk, made
  visible instead of hidden.
- Testnet GNOT has no value. Not for real money as-is.

## Run the tests

```bash
export GNOROOT=$HOME/gno          # gno v1.8.1 source checkout
export PATH="$HOME/.gno/bin:$PATH"
cd realm
gno fmt ./...
gno lint ./...
gno test -v ./...   # 7 tests: full circle, deadline close + strikes,
                    # pay guards, create/join/start guards, cancel,
                    # render pages, name sanitization
```

Note: the test file imports `gno.land/p/nt/uassert/v0`. On a normal
network `gno mod download` fetches it. (On the build VM, RPC POST was
blocked by the egress proxy, so the module cache was seeded manually
from the local gno checkout — see `scripts/gno-rpc-proxy.py` for the
related gnokey workaround.)

## Run locally (gnodev)

```bash
cd realm
gnodev .            # local devnet + gnoweb at http://localhost:8888
```

Create a circle from the Actions tab, join with other local keys,
start it, and pay each round — watch the pot land.

## Testnet (Onyx, chain `onyx-1`)

- Realm path: `gno.land/r/g1tjsaklhrg3rj7wcz2y4aupn5xq0u4m5w0wv8vl/ronde`
- Live link: https://onyx.testnets.gno.land/r/g1tjsaklhrg3rj7wcz2y4aupn5xq0u4m5w0wv8vl/ronde
- Deploy tx: `LUy2KQw3KwuaBA+uQPDMZQUSwvrFanM3vZkp4SMeFUU=` (height 1784545); seed circle "Arisan RT 05" tx `TuTARuMu6USNsG6z1eFqHcDFZZHnLACH7113Iyx/UwI=` (height 1784561).
- Deployer: throwaway testnet-only dev key `ronde-onyx`
  (`g1tjsaklhrg3rj7wcz2y4aupn5xq0u4m5w0wv8vl`). Holds no real money,
  never used on mainnet, recovery phrase never leaves the build machine.

Deploy (after funding the deployer from https://faucet.gno.land —
Onyx network; the faucet requires a captcha, so a human claims it):

```bash
python3 scripts/gno-rpc-proxy.py &   # only needed on the build VM
cd realm
gnokey maketx addpkg \
  -pkgpath "gno.land/r/g1tjsaklhrg3rj7wcz2y4aupn5xq0u4m5w0wv8vl/ronde" \
  -pkgdir . -gas-fee 100000ugnot -gas-wanted 40000000 \
  -chainid onyx-1 -remote 127.0.0.1:26657 ronde-onyx2
```

Then seed a demo circle so judges see a living realm, not an empty page:

```bash
gnokey maketx call -pkgpath "gno.land/r/g1tjsaklhrg3rj7wcz2y4aupn5xq0u4m5w0wv8vl/ronde" \
  -func CreateCircle -args "Arisan RT 05" -args 1000000 -args 10 -args 1440 \
  -gas-fee 20000ugnot -gas-wanted 5000000 \
  -chainid onyx-1 -remote 127.0.0.1:26657 ronde-onyx2
```

## Repo layout

```
realm/ronde.gno        the realm (single file, no external imports)
realm/ronde_test.gno   7 tests
realm/gnomod.toml      module = deploy path
scripts/gno-rpc-proxy.py  gnokey↔Onyx proxy for the build VM
demo/                  demo video + script
SUBMISSION.md          DoraHacks submission text, ready to paste
```

## Roadmap (retention phase)

- Mainnet deployment + monthly releases.
- Bid-based arisan variant (members bid discount for early pot —
  the other classic arisan form).
- GRC20 contributions (stablecoin circles).
- Reminder bot + shareable circle links for WhatsApp groups, where
  arisan actually lives.
