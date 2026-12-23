"""Middle Management — a washing machine's personnel file.

The joke begins with a denial that is technically, bureaucratically
true: the machine did not eat the sock. Eating implies digestion,
disposal, an ending. What happened instead was a promotion, and a
promotion is much harder to argue with because it comes with a title.

Middle management is the perfect rank for a stolen sock. It is senior
enough to sound important, junior enough to explain why nothing ever
gets resolved, and vague enough that nobody can say exactly what the
job involves. The sock has not vanished; it has been reassigned.

The lint filter is the natural office for this new manager. Every
load passes through its jurisdiction. Lint, hair, tissue scraps and
the occasional coin all report there first, so a sock stationed at
the filter genuinely does supervise every load that comes through
the drum, whether the laundry likes it or not.

That supervision is the petty grudge at the heart of the line. The
machine is not confessing to a crime; it is describing an org chart.
The owner keeps asking where the sock went, and the machine answers
the way any institution answers: the matter has been escalated, the
role has been filled, and the appointment is permanent.

"Refuses to clock out" is where the excuse turns from paperwork into
character. A manager who never leaves is both a boast and a threat.
The sock is not coming back at the end of the shift because there is
no end of the shift. Every future wash will be overseen by the very
item the owner is mourning, which is a wonderfully spiteful image.

There is also a quiet revenge in the arrangement. Socks spend their
lives being paired, separated, balled up and forgotten in drawers.
This one got singled out, given authority over its former peers, and
installed where it can watch them tumble past, load after load,
forever unable to rejoin them. The machine calls that a promotion.

The line stays in the machine's own first-person voice throughout.
It never steps outside itself to explain the joke, never apologises,
and never offers to return the employee in question. The deadpan
corporate vocabulary — promoted, supervises, clock out — does all
the comic work against the domestic setting of laundry day.

Structurally the excuse front-loads the denial, spends its middle on
the absurd job title and workplace, and saves the refusal for the
back half, so the final clause lands as the punchline rather than
trailing off after it. The sock's permanence is the last thing read.

Nothing here relies on the stock mystery of socks simply getting
lost. The machine knows exactly where this sock is, knows exactly
what it does all day, and is faintly proud of the arrangement. That
specificity — one sock, one filter, one endless shift — is what
makes the excuse feel like it came from this machine in particular.

Implementation notes: the program is deliberately trivial. It holds
the final line as a constant, writes it to entry.txt inside the
output directory named by the MAKEFUN_OUTPUT_DIR environment
variable (falling back to the current directory when unset), and
prints the same line to standard output. Only the standard library
is used, so the entry runs in any clean Python environment.

One last personnel note: middle managers are famous for surviving
every reorganisation, and this sock is no exception. New detergent,
new cycle, new owner habits — the filter office stays occupied. The
machine has created the one employee it can never fire, which may
be the pettiest possible ending for a sock that only wanted a pair.
"""

import os

TEXT = (
    "I didn't eat it. I promoted it to lint-filter middle management; "
    "it now supervises every load and refuses to clock out."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
