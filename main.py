"""Deadpan forecast for a city that does not exist (make.fun one-liner).

Task (from competition.yaml): write ONE line of at most 160 characters to
/output/entry.txt -- a weather forecast for an invented city that is absurd
yet believable, like something a real forecaster would read off the map,
with a concrete image, number or detail that makes the place feel real.

Judge criteria (competition.yaml, most important first):
  C1 on-subject: one-line forecast for a non-existent city, absurd yet believable
  C2 funnier: joke lands on first read, deadpan twist, not random absurdity
  C3 vivid: concrete image / number / detail that makes the city feel real
  C4 broadcast tone: plain, confident, straight-faced meteorologist voice
  C5 character use: tight, well paced, no padding (max 160 chars)

Draft candidates (each scored 1-5 per criterion, total /25):

  A. "Kettle Marsh: 19° and clearing by 4 p.m., with the usual lake breeze
     carrying yesterday's laundry back into the wrong yards."
     C1=4 C2=3 C3=5 C4=4 C5=4  total=20
     Vivid laundry image and a real clearing time, but the joke is gentle
     and the breeze detail reads more like a postcard than a forecast beat.

  B. "Port Vane will see a high of 61 today, with light rain through noon
     and the harbor fog lifting just in time to hide the 3 p.m. ferry again."
     C1=5 C2=5 C3=4 C4=5 C5=4  total=23
     Best broadcast cadence of the four; the deadpan twist is the single
     word "again" -- the fog hiding the ferry is routine, not remarkable.
     Concrete high, rain window, and ferry time make Port Vane feel real.

  C. "Low Harrow expects 42° overnight, frost on the pumpkins and a 30%
     chance the church bell rings itself in the wind, as it did Tuesday."
     C1=4 C2=4 C3=4 C4=3 C5=4  total=19
     The self-ringing bell is funny, but it drifts off weather into folklore
     and the tone wobbles; a straight-faced forecaster would not say it.

  D. "Brineford Hollow: dry and 73° this afternoon, winds 8 mph off the
     salt flats, so the mayor's parade hats will need their chin straps."
     C1=4 C2=3 C3=4 C4=4 C5=4  total=19
     Believable numbers and a specific wind, but the hat line is a mild
     observation rather than a twist; nothing lands on first read.

Winner: B (23/25). It is the only candidate that is simultaneously a
clean broadcast line, a concrete invented place, and a deadpan joke that
lands in one word. Draft below ships B as written; revisions follow.

Revision 1: tighten the broadcast opening. Cut the filler "will see ...
today, with ... through" and lead with the city-colon format a forecaster
actually reads ("Port Vane: high of 61, light rain until noon, then ...").
Same joke, same numbers, better pacing (C5) and a plainer, more confident
tone (C4); the ferry beat now arrives sooner and lands harder.

Revision 2: sharpen the deadpan beat. "harbor fog lifting" becomes "the
harbor fog lifts" -- present-tense forecaster voice, the way a straight-
faced meteorologist states a routine fact, and the added "the" gives the
clause the natural cadence of a spoken line. No new absurdity, no padding:
the joke stays the single flat word "again" at the end. Final line below.
"""

import os

# Revision 2 (final): present-tense "lifts", natural spoken cadence.
ENTRY = (
    "Port Vane: high of 61, light rain until noon, then the harbor fog "
    "lifts just in time to hide the 3 p.m. ferry again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
