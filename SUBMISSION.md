# DoraHacks submission — Ronde (ready to paste)

**Project name:** Ronde — arisan, on-chain

**One-liner:** Rotating savings circles (arisan/ROSCA) with the pot,
the draw, and everyone's payment reputation in a Gno realm.

**Description:**

Arisan is how millions of Indonesians save together: a circle each
puts the same amount in every round, one member takes the whole pot,
until everyone has taken it once. It runs on trust and a notebook —
the organiser holds the cash, the draw is folded paper in a bowl, and
a member who wins early and stops paying leaves no record.

Ronde moves the notebook and the pot on-chain. An organiser creates a
circle (fixed contribution, max members, round length). Members join,
the organiser starts, and every round each member pays exactly the
contribution into the realm. The last payment triggers an auditable
draw — sha256 over public state, recomputable by anyone — and pays
the pot instantly. If a deadline passes with payments missing, anyone
can close the round: the winner gets what was collected and
non-payers receive a permanent public strike. Reputation (rounds
paid/missed, pots won, reliability %) follows each address across all
circles.

Built as a single-file Gno realm with no external imports, 7 tests
covering the full lifecycle and every guard, and gnoweb pages for
circles, members, and plain-language rules. Money rules: exact
contributions only, direct-user-call payments only, state before
coins, pots only from collected funds.

**Live deployment (Onyx testnet):**
https://onyx.testnets.gno.land/r/g1tjsaklhrg3rj7wcz2y4aupn5xq0u4m5w0wv8vl/ronde

**Repository:** (fill GitHub URL after push)

**Demo video:** (fill after upload)

**Tech:** Gno realm (`chain`, `chain/banker`, `chain/runtime/unsafe`,
`crypto/sha256`), gnoweb Render UI, gnokey.

**Roadmap:** mainnet + monthly releases (retention), bid-based arisan
variant, GRC20/stablecoin contributions, WhatsApp reminder bot.
