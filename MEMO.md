# Memo: where Daentra goes next

**To:** Daentra
**From:** Nick, Kai and Sammy
**Date:** December 4, 2026

## The call

Keep selling to dentists. Go to racehorses next: the same Daentra box, on the treatment light in an equine clinic. Hospitals are the goal, but not the next step.

Why not hospitals now:
- **Time.** 35% of hospital executives say signing a contract for a new tool takes more than six months (Panda Health and Sage Growth Partners, 2022).
- **Money.** The median hospital operating margin for 2025 was 1.3% (Kaufman Hall, December 2025). Every purchase is a budget fight.
- **Competition.** 63% of hospitals on Epic already run an ambient AI tool, and Epic launched its own in February 2026 (AJMC, January 2026; STAT, February 2026).

Why racehorses:
- **The law already requires the record.** HISA Rule 2251 makes every vet who treats a racehorse report it electronically within 24 hours, at the track and off it. Today that record is typed in after the fact, and nothing checks it against what happened in the room.
- **The money is there.** HISA spends about $51M a year proving after the race what a horse was given. One insurer denied a $5M claim over a single injection (6th Cir. 2025).
- **It is the box Daentra already sells.** Camera on the light, computer on the light arm, nobody presses anything. Dental codes become the HISA report.

## Proof

**The fraud is real.**
- 2020: the FBI charged 27 people in a racehorse doping case. Trainer Jorge Navarro got 5 years and over $26M in restitution. Trainer Jason Servis got 4 years.
- HISA suspended a vet for two years over thousands of missing treatment records.
- April 2024: a Bill Mott horse broke down at Aqueduct and tested positive for flunixin. No vet had recorded it.
- In Australia, an industry panel said it is "not unusual to see a vet bill have 50% added" through the trainer's account. We found no proven US case of that.

**The data shows where horses die.** We joined New York's stewards rulings with its horse death records, two public files nobody joins. Trainers with an earlier drug ruling lose horses 2.55 times as often. Tested on 2023 to 2025, years the model never saw, our top 10% of flagged trainers caught 51.5% of deaths, against 39% for the obvious baseline. That is a pattern, not proof anyone will buy. And no public file shows what a horse was given. That is the gap the camera fills.

**Vets already pay for record tools.** EquiTrace charges a subscription to record treatments and is linked to HISA. Coggo AI charges $99 a vet a month for equine and ambulatory vets. As far as we found, neither one uses a camera, so neither sees the vial or the injection.

**What a horse owner said.** On December 4 Nick talked with a woman who owns and rides her own horses. Her words, close to exact: if there was a way for her to know all of that, she would be very interested. Her first question was who would pay for it. This is one short, informal conversation, not a buyer. No buyer has said yes yet.

## Who benefits

- **Owners:** see what their horse was given, itemized on the bill, and protect an asset that can be worth millions.
- **Vets:** the HISA report writes itself, and the record defends them if something goes wrong.
- **Honest trainers:** a record nobody can argue with.
- **Insurers:** fewer disputed claims.
- **HISA:** records made at the moment of treatment, not typed in later.

## Who pays (our proposal)

The vet buys the box: a one time install per treatment room, the way a dentist pays Daentra $695 per room. A small fee per treatment goes on the vet bill the owner already pays, the way dental visits cost $1 each. So the answer to the owner is: you would not buy the camera. Your vet would. You would see a small line on your bill, and you would get the record.

Later, insurers pay or give a discount for horses with verified records, because the record lowers their risk. Horse pricing is not set. These numbers are Daentra's dental prices, used as the model.

## What Daentra has to build

1. **Clinic room first, same box.** Teach it horse drug names, vial labels (drug and strength), syringe volume and injection site.
2. **Tie each record to the horse,** by its microchip or registration, so the record follows the horse.
3. **Send the report where it already goes.** Push the HISA report through HISA's link for vet software, the way EquiTrace and HVMS do, and print an itemized line for the owner's bill.
4. **Run the rules before the race.** Check each treatment against HISA's withdrawal and stand down windows when the horse is entered.
5. **Later, the barn.** A camera the vet wears, stall to stall, that works with no signal and holds up to dust. This is the one new piece of hardware.

## Who to reach, the offer, and the engine

| Who | Offer | Where to find them |
|---|---|---|
| Equine clinic vets | One pilot room | AAEP convention, December 7 to 11 |
| Racetrack vets | Design partner for the barn camera | NAARV, the racetrack vets' association |
| Owners | Verified records on their horses | Through their vets, and sales like Keeneland |
| Trainers | A record that protects honest barns | Through their vets |
| Insurers | Fewer disputed claims | Direct, once a pilot room has data |

The outreach engine is in `outreach/`. We copied a popular open source cold email generator (codebasics, MIT license) and reworked it for these five buyers. It reads a lead's website, picks the right offer and writes a first email. It only drafts. A person reads and sends every email. Run it with `python3 outreach/draft.py outreach/leads.example.csv --offline`.

## The path to hospitals

Dentists today. Equine clinics next. Then the barn. Then hospitals. The people who pay racehorse vet bills are wealthy: buyers spent a record $531.5M at one Keeneland sale in September 2025. Some own companies and sit on boards, and they know the people who run hospitals. That part is our bet. When hospitals start buying, Daentra walks in with revenue, proof and a warm intro.

## What we built

- A deck with a live demo of the clinic room record: `app/index.html` (`?cut` for the one minute version).
- The New York model and its data: `model/` and `data/sources.csv`.
- The outreach engine: `outreach/`.

All data is public. Trainer names are hidden. The camera reads in the demo are staged and labeled as staged.
