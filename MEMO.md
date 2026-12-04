# Memo: where Daentra goes next

**To:** Daentra
**From:** Nick, Kai and Sammy
**Date:** December 4, 2026

## The call

Keep selling to dentists. Go to racehorses next, with Daentra's camera on a stand the vet carries stall to stall. Hospitals are the goal, but not the next step.

Why not hospitals now:
- **Time.** 35% of hospital executives say signing a contract for a new tool takes more than six months (Panda Health and Sage Growth Partners, 2022).
- **Money.** The median hospital operating margin for 2025 was 1.3% (Kaufman Hall, December 2025). Every purchase is a budget fight.
- **Competition.** 63% of hospitals on Epic already run an ambient AI tool, and Epic launched its own in February 2026 (AJMC, January 2026; STAT, February 2026).
- **What we heard this week** (not yet sourced): hospital contracts can take 6 months to 3 years to close, and plugging a new system into hospital software is hard right now.

Why racehorses:
- **The law already requires the record.** HISA Rule 2251 makes every vet who treats a racehorse report it electronically within 24 hours, at the track and off it. Today that record is typed in after the fact, and nothing checks it against what happened in the room.
- **The money is there.** HISA spends about $51M a year proving after the race what a horse was given. One insurer denied a $5M claim over a single injection (6th Cir. 2025).
- **It builds on what Daentra already has.** The camera and the computer that write the dental record, with nobody pressing anything. Dental codes become the HISA report.

## Proof

**The fraud is real.**
- 2020: the FBI charged 27 people in a racehorse doping case. Trainer Jorge Navarro got 5 years and over $26M in restitution. Trainer Jason Servis got 4 years.
- HISA suspended a vet for two years over thousands of missing treatment records.
- April 2024: a Bill Mott horse broke down at Aqueduct and tested positive for flunixin. No vet had recorded it.
- In Australia, an industry panel said it is "not unusual to see a vet bill have 50% added" through the trainer's account. We found no proven US case of that.

**The data shows where horses die.** We joined New York's stewards rulings with its horse death records, two public files nobody joins. Trainers with an earlier drug ruling lose horses 2.55 times as often. Tested on 2023 to 2025, years the model never saw, our top 10% of flagged trainers caught 51.5% of deaths, against 39% for the obvious baseline. That is a pattern, not proof anyone will buy. And no public file shows what a horse was given. That is the gap the camera fills.

**Vets already pay for record tools.** EquiTrace charges a subscription to record treatments and is linked to HISA. Coggo AI charges $99 a vet a month for equine and ambulatory vets. As far as we found, neither one uses a camera, so neither sees the vial or the injection.

**What a horse owner said.** On December 4 Nick talked with a woman who owns and rides her own horses. Her words, close to exact: if there was a way for her to know all of that, she would be very interested. Her first question was who would pay for it. This is one short, informal conversation, not a buyer. No buyer has said yes yet.

## What is different

In dental, the patient comes to the chair, so the camera sits on the light. In racing, the vet goes to the horse, barn to barn. So Daentra builds a standing camera the vet carries, stall to stall.

## Who benefits

- **Owners:** see what their horse was given, itemized on the bill, and protect an asset that can be worth millions.
- **Vets:** the HISA report writes itself, and the record defends them if something goes wrong.
- **Honest trainers:** a record nobody can argue with.
- **Insurers:** fewer disputed claims.
- **HISA:** records made at the moment of treatment, not typed in later.

## Who pays, and how much (our proposal)

The vet carries the camera, so the vet buys it: **$7,900 per camera**. A **$10 fee per treatment** goes on the vet bill the owner already pays. So the answer to the owner is: you would not buy the camera. Your vet would. You would see a small line on your bill, and you would get the record.

Why those prices are fair:
- **The penalty is bigger.** One New York vet was fined $25,000 and suspended for two years for failing to report more than 3,000 treatments (TDN; he is appealing). The camera costs under a third of one fine.
- **The treatment is bigger.** One joint injection runs $200 to $1,000 (PetMD; The Horse). $10 is 1% to 5% of the treatment.
- **The money already moves through the vet bill.** Owners spend about $300 to $600 a month per horse on vet bills (owner and trainer surveys; these vary widely).
- **Vets already pay for less.** Coggo AI charges $99 a vet a month for a record tool with no camera.

Daentra charges dentists $695 per room and $1 a visit. Racing can pay more: one camera covers a vet's whole rounds, it has to be rugged and run on a battery, and a missing record costs five figures and a license.

Later, insurers pay or give a discount for horses with verified records. Racehorse insurance runs about 4% to 6.5% of the horse's value a year (DRF; Marshall+Sterling). On the $175,807 average Keeneland yearling, that is about $7,000 to $11,400 a year per horse.

Nobody has agreed to these prices yet. The stakes support them, and the first pilot vet is the real test.

## What Daentra has to build

1. **A standing camera the vet carries.** The same camera and computer as dental, on a stand that sets up beside the horse, runs on a battery, works with no signal and holds up to barn dust. This is the one new piece of hardware.
2. **Teach it horses.** Horse drug names, vial labels (drug and strength), syringe volume and injection site.
3. **Tie each record to the horse,** by its microchip or registration, so the record follows the horse.
4. **Send the report where it already goes.** Push the HISA report through HISA's link for vet software, the way EquiTrace and HVMS do, and print an itemized line for the owner's bill.
5. **Run the rules before the race.** Check each treatment against HISA's withdrawal and stand down windows when the horse is entered.

## Who to reach, the offer, and the engine

| Who | Offer | Where to find them |
|---|---|---|
| Equine vets | A pilot camera to carry on their rounds | AAEP convention, December 7 to 11 |
| Racetrack vets | First pilot cameras, stall to stall | NAARV, the racetrack vets' association |
| Owners | Verified records on their horses | Through their vets, and sales like Keeneland |
| Trainers | A record that protects honest barns | Through their vets |
| Insurers | Fewer disputed claims | Direct, once the pilot cameras have data |

The outreach engine is in `outreach/`. We copied a popular open source cold email generator (codebasics, MIT license) and reworked it for these five buyers. It reads a lead's website, picks the right offer and writes a first email. It only drafts. A person reads and sends every email. Run it with `python3 outreach/draft.py outreach/leads.example.csv --offline`.

## The path to hospitals

Dentists today. Racehorse vets next. Then hospitals. The people who pay racehorse vet bills are wealthy: buyers spent a record $531.5M at one Keeneland sale in September 2025. Some own companies and sit on boards, and they know the people who run hospitals. That part is our bet. When hospitals start buying, Daentra walks in with revenue, proof and a warm intro.

## What we built

- A deck with a live demo of the treatment record: `app/index.html` (`?cut` for the one minute version).
- The New York model and its data: `model/` and `data/sources.csv`.
- The outreach engine: `outreach/`.

All data is public. Trainer names are hidden. The camera reads in the demo are staged and labeled as staged.
