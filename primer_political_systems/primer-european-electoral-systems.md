# A Practical Primer on European Electoral Systems

## What This Covers

Ten European national electoral systems: how each converts votes into seats, how seats translate into governments, and how the design of each system shapes political outcomes in practice. The primer includes comparative analysis, worked numerical examples, and a framework for evaluating coalition risk.

*Sources are linked where specific claims are checked; examples and interpretations have the limits stated in their sections. This is not a claim that every statement has been independently verified.*

**Review date: 12 October 2026.** Election examples are dated historical outcomes, not live cabinet or parliamentary membership trackers. Denmark and Sweden's examples include their 2026 elections; government formation is discussed only where supported by the cited record.

## What This Is Not

This is not a complete history of electoral-system evolution, and it makes no argument for which system is best. It is not a guide to voting as a citizen in any particular country. The EU Parliament election process is used as contextual scaffolding, but this primer is about domestic systems, not the EU legislature itself.

European voting systems are different ways of solving the same problem: turning votes into seats and seats into governments. They optimise for different priorities, including proportional fairness, local MP accountability, party control, and coalition stability. That is why systems that look similar on paper can produce very different political outcomes.

In this primer, an electoral system means the rules that convert votes into seats. A constitutional system means the rules that allocate executive authority and parliamentary accountability. A political outcome means the government, coalition, or bargaining pattern produced after those rules interact with parties, geography, and political choices. The terms are related, but they are not interchangeable.

If you want the short version, the real argument underneath almost every European system is this: how much should the system reward a clear winner, and how much should it try to mirror the actual shape of the vote? Once you see that trade-off, the rest of the map gets easier to read.

```{=latex}
\newpage
```

## Notation

The formulae in this primer use the following symbols. Vote and seat shares are percentages on the same scale within each calculation.

| Symbol | Meaning | First use |
|---|---|---|
| $V$ | Valid votes in a district or election | Droop quota |
| $S$ | Seats available in that district or election | Droop quota |
| $v_i$ | Vote share of party $i$ | Gallagher index |
| $s_i$ | Seat share of party $i$ | Gallagher index |
| $G$ | Gallagher index of vote-seat disproportionality | Gallagher index |
| $M$ | District magnitude, or number of seats in a district | District magnitude comparison |

No complex-number convention is needed: this primer contains no imaginary unit.

## Foundational Concepts

### The Core Electoral Trade-Off

There are really four things that electoral systems keep juggling:

1. Proportionality: does 30 percent of the vote get roughly 30 percent of the seats?
2. Local accountability: do voters get a specific person they can blame, praise, or lobby?
3. Party control: does the party leadership decide who gets in, or do voters have real influence over candidates?
4. Stability: does the system tend to produce single-party governments, or does it push parties into coalitions and bargaining?

No system nails all four. Every design picks a flavour of trade-off. The UK, Germany, Ireland, Spain, Italy, the Netherlands, Denmark, and Sweden have parliamentary systems. France and Romania are **semi-presidential**: a directly elected president shares executive authority with a prime minister and a government accountable to parliament. That constitutional distinction is separate from the electoral formula: France uses two-round legislative contests, while Romania uses list PR. France's [constitutional framework](https://www.justice.gouv.fr/sites/default/files/2026-04/systeme_juridique_et_judiciaire_france.pdf) and Romania's [Constitution, Articles 81, 103, and 109](https://www.wipo.int/wipolex/en/legislation/details/3589) establish the respective executive arrangements.

### How the EU Layer Fits Above National Elections

For EU member states, European politics operates across two interacting levels of democratic authority:

1. National constitutional systems (who forms the government in each state).
2. EU institutions (where member states and EU-level representatives co-legislate).

Those levels are linked but not identical. You do not vote in one election and get one single chain of command all the way up. The UK is included here as a European comparison, but it left the EU on 31 January 2020. It no longer sends ministers to the EU Council or elects UK members of the European Parliament. Its government engages the EU externally, including through the withdrawal and trade and cooperation agreements; that relationship does not give it a member state's vote in EU lawmaking. See the [Council's withdrawal account](https://www.consilium.europa.eu/en/policies/the-eu-uk-withdrawal-agreement/) and [EU-UK relationship](https://www.consilium.europa.eu/en/policies/united-kingdom/), and the [Parliament's account of UK seats](https://www.europarl.europa.eu/thinktank/en/document/EPRS_ATA(2020)646202).

#### The Core EU Institutions in Plain English

1. European Council: Heads of state or government from each member state. Sets strategic direction.
2. Council of the European Union (Council of Ministers): National ministers by policy area. Co-legislates with Parliament.
3. European Parliament: Directly elected by EU citizens. Co-legislates with the Council.
4. European Commission: Proposes legislation, enforces EU law, manages implementation.
5. Court of Justice of the European Union (CJEU): Final interpreter of EU law.

#### What National Elections Actually Change at EU Level

In an EU member state, national elections help determine who forms the government. Its head of state or government sits in the European Council, and its ministers represent it in the Council of the EU. A change of government can therefore change the state's position in EU bargaining; it does not automatically change the separate European Parliament election result.

At the same time, European Parliament elections run on their own cycle and party groups. That creates a dual-democratic system:

1. National executive legitimacy channel.
2. Transnational parliamentary legitimacy channel.

#### Why This Matters for Analysis

If you only model national seat arithmetic, you miss part of the policy pipeline. For an EU member state, political-risk analysis often needs both:

1. Domestic government-formation logic.
2. EU coalition and qualified-majority dynamics.

That is the frame for the country sections below: each electoral system is explained together with the constitutional structure it feeds into.

#### A Practical EU Policy-Flow Walkthrough

The following **hypothetical** energy-efficiency file shows a possible
connection, not an account of an actual election or law. Assume a Commission
proposal under a legal basis using the ordinary legislative procedure and
qualified-majority voting in the Council. The proposal would require large
industrial sites to publish an annual energy-use report from 2029. It is a
fictional regulation: the dates, political positions, vote totals and outcome
below are invented to make the decision traceable.

1. **National election and government.** In an EU member state called State X,
   the election returns 48 of 100 national parliamentary seats to a party
   favouring the 2029 start, 32 to a party seeking 2032, and 20 to others.
   No party has a majority. The first two form an 80-seat government and agree
   that its minister will support a 2031 start. This is an assumed coalition
   agreement, not a result mechanically determined by seat shares.
2. **Council bargaining.** The outgoing government opposed the proposal.
   Before the election, suppose 16 of 27 governments backed a 2031 compromise,
   representing 60% of the EU population. State X represents an assumed 7%
   and was among the 11 opposed. After the new cabinet instructs its minister
   to support the compromise, suppose the other positions remain fixed: 17
   governments representing 67% now support it.
3. **Parliament and negotiation.** Separately elected MEPs keep their existing
   seats. Assume Parliament's negotiators seek a 2030 start and the Council's
   mandate seeks 2031. They provisionally agree on 2031 with annual reporting;
   the Commission accepts that text. This agreement is a negotiated assumption,
   not a consequence of the national election alone.
4. **Formal decisions and policy.** Assume Parliament adopts that same text at
   first reading by 420 votes to 200, with 20 abstentions. The assumed Council
   vote is 17 of 27 representing 67%, satisfying both the 15-state and 65%
   thresholds for this Commission proposal. The Council approves Parliament's
   position, so the regulation is adopted: the fictional reporting obligation
   starts in 2031. National authorities must apply and enforce the adopted
   rules; under [Article 288 TFEU](https://eur-lex.europa.eu/eli/treaty/tfeu_2016/art_288/oj),
   a regulation is directly applicable, though implementation may
   require domestic administrative arrangements.

The initial Council bloc cleared the state-count threshold but not the
population threshold. It had 11 opposing states, so the exception for a
blocking minority of fewer than four states does not apply. Under the assumed
unchanged positions, State X's switch changes the Council arithmetic; it does
not itself create the Commission proposal, settle Parliament's vote or prove
that other governments would have stayed fixed. The Council's [qualified
majority rules](https://www.consilium.europa.eu/en/council-eu/how-does-the-council-vote/qualified-majority/),
Parliament's [ordinary legislative procedure](https://www.europarl.europa.eu/olp/en/ordinary-legislative-procedure/overview)
and [interinstitutional negotiation guidance](https://www.europarl.europa.eu/olp/en/interinstitutional-negotiations)
explain the real institutional steps. Actual voting rules depend on legal basis
and participation; a trilogue agreement is provisional until the institutions
formally approve the same text.

A national election changes neither the separately elected Parliament's seats
nor the UK's position outside EU lawmaking. Real coalition formation, votes,
populations and implementation are evidence to investigate, not outputs of
this invented example. The forecasting question is which positions would have
to change, and whether both institutions could approve the same text.

#### Two EU Legislative Pathway Sketches

The two sketches below identify stages to investigate on real files. They are not verified histories or complete accounts of actual outcomes.

##### Pathway A: Carbon Border Adjustment Mechanism Style File

1. Commission drafting: DG-level design sets scope, reporting obligations, and timeline assumptions.
2. Parliament first pass: committee work pushes amendments on sector coverage, transition timing, and enforcement burden.
3. Council position: member-state governments split over competitiveness risk, exemptions, and implementation cost.
4. Trilogue compression: Parliament and Council trade breadth for feasibility, often tightening compliance but phasing in sanctions.
5. Formal adoption: final legal text reflects both climate ambition and industrial policy constraints.
6. National execution: customs authorities, environment ministries, and finance ministries implement with uneven administrative speed.

Analytical takeaway: changes in national governing coalitions can materially shift Council red lines even when Parliament party-group balance is stable.

##### Pathway B: Electricity Market Reform Style File

1. Trigger event: energy-price shock creates political urgency.
2. Commission package: proposal balances market design stability with consumer-protection pressure.
3. Council fault lines: some states prioritise fiscal shielding and contracts-for-difference scale; others prioritise market discipline and cross-border neutrality.
4. Parliament bargaining: groups align around affordability messaging but diverge on intervention depth.
5. Trilogue outcome: compromise text often includes broad framework language with delegated detail left to implementation stages.
6. Domestic political return loop: national governments claim credit or assign blame, feeding back into subsequent election campaigns.

Analytical takeaway: emergency-driven files can pass quickly, but downstream implementation risk rises when compromise language is politically broad and technically thin.

### The Cleanest Mental Model

The easiest way to think about these systems is on a spectrum.

At one end, you have pure winner-takes-all systems. One district, one winner, everyone else goes home annoyed. That is the UK.

Then you get systems that soften the blow by adding a second round or a ranked ballot. France does that with a runoff, and Ireland does it with transfers.

Then you get proportional systems, where the goal is not to manufacture a fake majority but to mirror the vote more faithfully. Spain, the Netherlands, Denmark, Sweden, and Romania live somewhere on that terrain, though each one does it differently.

Finally, you get hybrid systems like Germany and Italy, which try to mix local representation with proportional outcomes. Germany does it in a very deliberate compensatory way. Italy does it more as a side-by-side blend of district races and list seats.

That is the whole game. Everything else is detail.

## The 10 Electoral Systems

### The United Kingdom: First-Past-the-Post

The UK is the simplest system in this group, and simplicity is both its strength and its curse.

The country is split into 650 constituencies, and each constituency elects one MP. You get one vote. The candidate with the most votes wins. That is it. No transfers. No second round. No topping up. No proportional correction later.

That means the system is incredibly good at producing a clear local winner. You know exactly who your MP is, and that MP knows exactly which patch of turf they are supposed to represent. But the national result can be wildly disproportional.

Toy example:

| Candidate | Votes |
| --- | ---: |
| Alice | 36% |
| Bob | 34% |
| Charlie | 20% |
| Dana | 10% |

Alice wins, even though 64 percent of voters picked someone else.

That is the central FPTP trade-off. It is clean and decisive, but it wastes many votes and can punish parties whose support is spread thinly across the country.

The political effect is familiar: fewer parties, more tactical voting, and governments that often have a working majority without needing a coalition.

### France: Two-Round Voting

France is still winner-takes-all in spirit, but it adds a second round so that the final winner usually has broader support.

France's semi-presidential system has two separate electoral mandates. The presidential election chooses the head of state; legislative elections choose the 577-member National Assembly. The president appoints the prime minister, but the government can be brought down by the Assembly. A presidential win therefore does not guarantee a legislative majority or a cabinet that can survive a censure vote.

In presidential elections, if nobody gets an outright majority in round one, the top two go to a runoff. In legislative elections, the rule is a bit looser: candidates can qualify for round two if they clear a threshold tied to registered voters, which means local races can sometimes become three-way or even four-way contests before some candidates withdraw.

That makes France feel less brutal than the UK system. You can vote sincerely in round one, then use round two to settle the real fight. In practice, round two often becomes a referendum on who should be blocked rather than a pure love letter to one candidate.

Toy example:

Round 1:

| Candidate | Votes |
| --- | ---: |
| Left | 31% |
| Centre | 24% |
| Hard Right | 29% |
| Other | 16% |

Nobody wins outright, so the top two or three relevant contenders move forward, depending on the election type. In legislative races, whether the third candidate here (Centre, at 24%) actually qualifies for round two depends on turnout, since the threshold is measured against registered voters rather than votes cast, not against the other candidates' totals. Then the losing camps may negotiate, withdraw, or ask their supporters to consolidate around one side.

That is why French elections can get very political between rounds: the system creates a bargaining window, not just a counting process.

The presidential runoff guarantees a majority of valid votes for the winner. A legislative second round can be won by plurality in a race with three or more candidates. Both give voters a chance to regroup after the first pass; neither guarantees proportional seats or a governing majority in the Assembly.

### Ireland: STV, or Ranked Choice With Actual Teeth

Ireland is where the ballot gets more elegant and more complicated at the same time.

Voters rank candidates: 1, 2, 3, and so on. Seats are won in multi-member constituencies using the Droop quota, which is roughly the minimum vote share needed to guarantee a seat in a district with several seats. Eligible surplus votes transfer when the count rules require their distribution. Otherwise, the lowest candidate may be excluded and their ballots transferred, or the remaining seat filled without a further transfer.

This is one of the nicest systems to explain with an example because it feels almost intuitive once you watch the count move.

Take a fictional three-seat constituency with 100 valid ballots. The quota is
$\lfloor 100/(3+1)\rfloor+1=26$: divide by one more than the number of seats,
discard any remainder, then add one. The complete ranking profile below uses
only the preferences shown; a voter need not rank every candidate.

| Ballots | Ranked preferences |
| ---: | --- |
| 30 | Alice > Bob > Charlie > Dana |
| 23 | Bob only |
| 15 | Charlie > Dana |
| 5 | Charlie only |
| 14 | Dana only |
| 10 | Eve > Dana |
| 3 | Eve only |

This example follows the Irish paper-count approach for the operations it
uses. At the first count, examine all of Alice's papers for next available
preferences. Transfer her surplus as whole papers, allocated proportionally
among transferable next-preference groups. For a candidate elected after a
transfer, examine the last parcel received when distributing that surplus.
Distribute a surplus when it can elect the highest continuing candidate,
bring the lowest level with the next lowest, or meet an applicable deposit or
expense threshold. Reconsider pending surpluses after every count. On an
exclusion, transfer each paper to its next continuing candidate; a paper
with none is non-transferable. A final seat can be filled below quota without another exclusion when the
lowest candidate plus all pending surpluses cannot overtake the other, subject
to the applicable deposit or expense rule. The [Electoral Commission's
explanation](https://www.electoralcommission.ie/irelands-voting-system/) and
the [government count guide](https://assets.gov.ie/111110/03f591cc-6312-4b21-8193-d4150169480e.pdf)
describe the broader rules. This profile avoids ties, fractional allocation
and competing surpluses; real counts must apply the prescribed rules for
those cases, not infer them from this example.

| Count | Alice | Bob | Charlie | Dana | Eve | Exhausted |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| First | 30 | 23 | 20 | 14 | 13 | 0 |
| Alice surplus | 26 | 27 | 20 | 14 | 13 | 0 |
| Bob surplus | 26 | 26 | 21 | 14 | 13 | 0 |
| Exclude Eve | 26 | 26 | 21 | 24 | — | 3 |

“Exhausted” counts papers that have no continuing preference on exclusion;
the dash marks a candidate who has been excluded.

Alice exceeds the quota by four, enough to elect the highest continuing
candidate, Bob, who has 23. All 30 of her ballots next prefer Bob, so four
whole papers go to him and she retains 26. Bob now has 27 and a surplus of
one. At this point Eve has 13 and Dana 14: one vote could bring the lowest
level with the next lowest, so Bob's surplus is distributed. His last parcel
consists of the four Alice papers, all next preferring Charlie; one therefore
transfers to Charlie and Bob retains 26.

With no surplus left, Eve is excluded. Ten of her papers go to Dana; three
have no further preference and leave the continuing count. Charlie then has
21 against Dana's 24. With one seat left, no pending surplus and both candidates
above the applicable one-quarter-quota deposit or expense threshold, Charlie
cannot catch Dana. The count can finish without transferring Charlie's papers:
Dana is deemed elected below the quota. The winners are **Alice, Bob and
Dana**. At the end, $26+26+21+24+3=100$ papers are accounted for, including
Charlie's untransferred 21 and the three non-transferable Eve papers.

The profile shows why first preferences alone cannot determine the seats:
Charlie starts ahead of Dana, but Eve's transfers reverse their order. A
non-transferable ballot still counted for its earlier choice; it simply has
no continuing preference at exclusion. With a different ranking profile, the
same first-preference totals could produce a different result. Even this full
profile does not illustrate all the legal details of an Irish count, including
how a returning officer resolves rounding, ties or the selection of individual
papers within a transferred parcel.

The nice part is that voters can support people, not just logos. They can rank candidates from the same party or across parties, which increases voter agency.

The trade-off is count complexity. STV is proportional, but it is not neat. It can take time, especially with paper ballots and transfers that need careful handling.

### Germany: Mixed-Member Proportional

Germany is probably the cleanest example of a system that tries to have both a local MP and a fair overall party result.

Voters get two votes. One is for a local constituency candidate. The other is for a party. The party vote is the important one because it determines how many seats the party deserves overall. Local winners are then added in, and list seats are used to bring each party up to its proportional share.

That is the key German idea: the seat total follows the party vote, not the district races.

Toy example:

| Party | Party vote | Entitled seats |
| --- | ---: | ---: |
| A | 40% | 40 |
| B | 30% | 30 |
| C | 30% | 30 |

In a 100-seat chamber, now imagine Party A wins 45 local districts while Party B wins 10 and Party C wins 5. Under older versions of the system, the parliament would grow to accommodate the overhang. Under the newer German rules, the seat total is capped and some constituency winners from the overrepresented party may not be seated.

Still, the logic is consistent: Germany wants the final parliament to match the party vote as closely as possible without completely abandoning local districts.

This is why Germany is often treated as the gold standard for proportional mixed systems.

### Italy: Rosatellum, the Hybrid That Is Not Fully Compensatory

Italy’s current system is a mixed setup, but it is not the same kind of balance as Germany’s.

Roughly speaking, some seats are won in single-member districts and the rest are filled from party lists. The key point is that the two parts do not fully compensate each other the way German MMP does. So it is mixed, but not truly proportional in the clean compensatory sense.

Italy also uses thresholds, which helps keep the legislature from fragmenting too far, and it strongly encourages pre-election alliances. In plain English: if you are a serious party in Italy, you usually need friends.

This system tends to reward coalitions, tactical coordination, and compromise before the vote, while still allowing post-election instability when alliances are necessity-driven.

The easiest way to think about Italy is: it tries to combine local races and proportional lists, but the marriage is looser and less elegant than Germany’s.

### Spain: Closed-List PR With D'Hondt

Spain is proportional, but not in a perfectly smooth way.

Voters pick a party list, not individual candidates. The parties control the ranking. Seats are allocated by province, and the D'Hondt method slightly favours larger parties. Small provinces also get minimum seat guarantees, which gives rural areas extra weight and makes the overall system less proportional than a simple nationwide PR design.

Toy example in a 5-seat province:

| Party | Votes |
| --- | ---: |
| A | 100,000 |
| B | 75,000 |
| C | 45,000 |
| D | 15,000 |

Using D'Hondt, the seats might go 2, 2, 1, 0. That is proportional-ish, but not perfectly so, and in a smaller district the weaker parties can be squeezed out completely.

Spain is useful because it shows that PR is not automatically ultra-fair. District size and formula design can quietly reshape outcomes.

### The Netherlands: The Purest Big-Tent Party System in This Set

The Netherlands is one of the closest things Europe has to a national-scale party-list PR machine.

The whole country is effectively one constituency for the House of Representatives. Voters cast a vote for a party list or a specific candidate on that list. Seats are allocated nationally. The natural threshold is tiny because there are 150 seats, so one seat is roughly 0.67 percent of the vote.

That means very small parties can get in, and political fragmentation is normal. Coalitions are not an accident in the Netherlands. They are the basic operating system.

One useful detail is that voters are not completely locked out of candidate choice. It is a semi-open, or flexible-list, system: a candidate needs preference votes exceeding roughly a quarter of the electoral quota to jump the list order, and in practice list order still decides the vast majority of seats. The party still controls the overall list structure, but voters have more say than in a closed-list system like Spain.

Toy example:

| Party | Vote share | Seats in a 150-seat chamber |
| --- | ---: | ---: |
| A | 30% | 45 |
| B | 20% | 30 |
| C | 15% | 23 |
| D | 10% | 15 |
| E | 5% | 7-8 |

That is the basic Dutch story: lots of parties, lots of bargaining, lots of proportionality, and very little room for manufactured majorities.

In one sentence: Dutch voters are effectively allocating national political shares rather than choosing local winners.

### Denmark: Proportional Representation With a Top-Up Safety Net

Denmark is a great example of a system that looks proportional, feels proportional, and still has enough moving parts to keep political scientists busy.

The Folketing has 179 seats, but the key design is the split between constituency seats and levelling seats. Voters usually get one vote. That vote helps elect a candidate in a district and also feeds the overall proportional allocation. Levelling seats then correct for distortions so the national result lines up with the vote.

Denmark also uses thresholds, but they are not a blunt wall that shuts everyone out. Parties can qualify through different routes, including winning a constituency seat or clearing a national vote threshold.

Why this matters: Denmark combines high proportionality with a local district feel, sitting between Dutch national PR and Ireland's candidate-centred model.

Toy example:

Suppose Party A does very well in a few districts but not as well nationally. The district seats may temporarily overstate its strength. Then the levelling seats are used to pull the final seat total back towards its real vote share.

That is the whole point of the system: local results first, proportional correction afterwards.

### Sweden: Proportional, Open-List, and Slightly More Candidate-Friendly

Sweden uses list PR with a modified Sainte-Laguë method, multi-member districts, and adjustment seats. It is proportional, but not mechanically identical to Denmark or the Netherlands.

The ballot is more open than in Spain. Voters can cast a personal vote for a candidate, and if that candidate clears the preference threshold, they can jump the list order. So the party still matters, but voters are not completely stuck with the party leadership's preferred ranking.

There is also a national threshold, plus a constituency threshold route in some cases. The result is usually a fairly proportional parliament with a manageable number of parties, plus a political culture that is comfortable with minority governments and case-by-case support.

Toy example:

| Party | Vote share | Seat share |
| --- | ---: | ---: |
| A | 30% | about 30% |
| B | 20% | about 20% |
| C | 10% | about 10% |

The exact seat numbers will move around because of district allocation and adjustment seats, but that is the overall point: the system tries very hard to make votes and seats line up.

Sweden is more proportional than France or the UK, more open than Spain, and more party-list-driven than Ireland.

### Romania: Closed-List PR With Thresholds and a Very Political Reality

As of October 2026, Romania uses closed-list proportional representation for its parliament. Parties submit lists, voters choose a list, and seats are allocated with thresholds that weed out the smallest parties.

This parliamentary ballot sits within a semi-presidential constitution. Voters elect the president separately; the president designates a prime-ministerial candidate after consultations, and the proposed government needs parliament's confidence. The government is politically accountable to parliament. A presidential result and a parliamentary list result therefore answer different questions about who can govern.

The important thing here is that Romania gives you a very classic list-PR shape, but with enough thresholds and district structure to keep things from fragmenting completely. National minorities also get special treatment in the system, which is a reminder that electoral design is often doing double duty: it is not just about arithmetic, it is also about political inclusion.

Toy example:

| Party | Vote share |
| --- | ---: |
| A | 22% |
| B | 18% |
| C | 13% |
| D | 12% |
| Others | below threshold |

The parties above the threshold convert votes into seats through the list formula. Parties below the threshold get nothing, which is why thresholds matter so much in PR systems. They are the difference between a parliament with a long tail of tiny parties and a parliament that is merely crowded.

Romania shows that PR does not automatically mean open candidate choice or endless fragmentation. Closed lists and thresholds can make PR feel centralised and party-driven.

## Comparative Lenses

### Ten Mini Case Studies: How Votes Became Governments

These are compact snapshots of specified election cycles. The UK, Ireland, Italy and Spain cases were checked against the linked records on 7 December 2026; other cases retain their 7 October review boundary. Seat counts refer to the election outcome, before subsequent vacancies or changes of party. They illustrate translation logic; they do not establish that an electoral formula alone caused the eventual coalition choice.

#### United Kingdom

In the 4 July 2024 election, Labour won 411 of 650 Commons seats on 33.7 percent of UK votes, according to the [House of Commons Library's results](https://commonslibrary.parliament.uk/research-briefings/CBP-10009/), which compile local declarations. Keir Starmer was [appointed prime minister on 5 July](https://www.gov.uk/government/news/ministerial-appointments-july-2024). The recorded vote-seat gap reflects the allocation of seats by constituency rather than a national proportional allocation. The large initial majority gave the government room in Commons votes; it did not guarantee agreement within the governing party or success on every policy.

#### France

The legislative elections of 30 June and 7 July 2024 produced no absolute majority in the 577-seat Assembly: 289 seats were needed. The official electoral labels gave Union of the Left 178 seats, Ensemble 150, and National Rally 125; these labels differ from some media bloc totals and from the parliamentary groups formed later. Between-round withdrawals helped change local contests without creating a governing majority. Governing consequence: the president's power to appoint a prime minister could not supply the Assembly support needed for durable government. Sources: [Interior Ministry final results](https://www.interieur.gouv.fr/actualites/actualites-du-ministere/elections-legislatives-2024-resultats-definitifs) and [IPU election record](https://data.ipu.org/parliament/FR/FR-LC01/election/FR-LC01-E20240630/).

#### Ireland

In the 29 November 2024 election, [Oireachtas returns](https://data.oireachtas.ie/ie/oireachtas/electoralProcess/electionResults/dail/2025/2025-04-02_34th-dail-general-election-results_en.pdf) record 21.86 percent of first preferences and 47 elected candidates for Fianna Fáil, 20.80 percent and 38 for Fine Gael, and 19.01 percent and 39 for Sinn Féin. The outgoing Ceann Comhairle was automatically returned, making Fianna Fáil's new Dáil total 48; the [Oireachtas profile](https://data.oireachtas.ie/ie/oireachtas/libraryResearch/2026/2026-11-17_spotlight-profile-of-the-34th-dail-and-27th-seanad_en.pdf) gives 48, 38 and 39 respectively in the 174-seat chamber. Fianna Fáil and Fine Gael's 86 seats were short of the 88 needed for a majority. On 23 January 2025, [Micheál Martin's nomination statement](https://www.gov.ie/en/department-of-the-taoiseach/speeches/speech-by-miche%C3%A1l-martin-on-the-nomination-of-taoiseach/) acknowledged support from both parties and the Regional Independent Group. The arithmetic explains why further support mattered; it does not make that particular agreement inevitable or establish the later composition of the government.

#### Germany

Germany's 23 February 2025 election, following the collapse of the SPD-Greens-FDP "traffic light" coalition, shows proportionality and political exclusions working together. The FDP's 4.3 percent missed the 5 percent threshold; CDU/CSU won 28.5 percent and 208 seats, AfD 20.8 percent and 152, and SPD 120 seats in the capped 630-seat Bundestag. CDU/CSU and SPD together had 328 seats, above the 316 needed for a majority. That coalition was a political choice, not a mathematical necessity: CDU/CSU and AfD also had a numerical majority, but cooperation with AfD was excluded by CDU/CSU. Merz became chancellor on 6 May 2025, after the coalition agreement in April. Governing consequence: thresholds and the seat cap shaped the chamber, while parties' willingness to cooperate determined which majority became a government. Sources: [Federal Returning Officer's final result](https://www.bundeswahlleiterin.de/info/presse/mitteilungen/bundestagswahl-2025/29_25_endgueltiges-ergebnis.html) and [Bundestag chancellor election](https://www.bundestag.de/dokumente/textarchiv/2025/kw19-de-kanzlerwahl-1062470).

The German coalition discussion also draws on [CDU's explicit pre-election rejection of cooperation with AfD](https://www.cdu.de/aktuelles/cdu-deutschlands/friedrich-merz-gemeinsam-mit-der-union-kaempfen/). This party statement documents a political constraint, not an electoral rule.

#### Italy

In the 25 September 2022 election, the Interior Ministry's [28 September provisional Chamber allocation](https://dait.interno.gov.it/documenti/Camera_riparto_italia_20220925.pdf) records 121 single-member winners for the centre-right coalition among the 146 covered by its national table. The Chamber's later [election committee report](https://www.camera.it/leg19/824?anno=2025&commissione=16&giorno=24&mese=06&tipo=A&view=filtered_scheda_bic) confirms 114 proportional seats for its lists. These figures describe distinct parts of the mixed system, not a single national proportional conversion. [Giorgia Meloni was appointed to form a government on 21 October and sworn in on 22 October](https://www.camera.it/temiap/2023/05/08/OCD177-6358.pdf); the Chamber [voted confidence on 25 October by 235 to 154](https://documenti.camera.it/leg19/resoconti/assemblea/html/sed0004/sommario.htm). Shared candidacies can avoid competition within an alliance in a single-member contest, but these records alone do not measure how many seats alliance coordination caused or guarantee later cabinet unity.

#### Spain

In the 23 July 2023 election, the [Congress election dossier](https://www.congreso.es/backoffice_doc/prensa/notas_prensa/99427_1692877250184.pdf) records 137 of 350 seats for the PP and 121 for the PSOE; neither reached the 176-seat absolute majority. After an unsuccessful PP candidate's investiture, [Congress recorded Pedro Sánchez's investiture on 16 November](https://www.congreso.es/es/notas-de-prensa?_notasprensa_mvcPath=detalle&_notasprensa_notaId=45970) by 179 votes to 171, with support from several parliamentary groups beyond his own. The result illustrates that winning the most seats and winning investiture are different events. It does not by itself establish the durability of any later agreement.

#### Netherlands

The 29 October 2025 Dutch election followed the collapse of the Schoof coalition, in which PVV was the largest party. D66 and PVV each won 26 of 150 seats, but D66 had more votes: a seat tie is not a vote tie. The D66-VVD-CDA government under Rob Jetten was sworn in on 23 February 2026 with 66 seats, short of the 76 required for a majority. Governing consequence: proportional representation preserved a fragmented chamber, and the resulting minority cabinet needed support beyond its own parties. Winning the most votes did not itself supply a governing majority. Sources: [Kiesraad's final election record](https://www.kiesraad.nl/adviezen-en-publicaties/publicaties/2025/11/07/proces-verbaal-van-de-uitslag-van-de-verkiezing-van-de-tweede-kamer-2025-d.d.-7-november-2025) and [government's inauguration record](https://www.government.nl/latest/news/2026/02/23/jetten-government-sworn-in).

#### Denmark

In the 24 March 2026 election, Socialdemokratiet won 21.8 percent of votes and 38 of the 175 seats allocated in Denmark proper. SF won 20 seats, Venstre 18, and Moderaterne 14. The outgoing Socialdemokratiet-Venstre-Moderaterne combination thus held only 70 of those seats; the Folketing also includes four separately elected North Atlantic seats, for 179 in total. Governing consequence: PR with compensatory seats preserved broad representation but did not reproduce the outgoing coalition's majority. This is election arithmetic, not a claim about the eventual cabinet or its external support. Source: [official Statistics Denmark election tables](https://www.valg.im.dk/Media/639117581241830159/Danmarks%20Statistiks%20opgrelse%20af%20folketingsvalget%20den%2024.%20marts%202026.pdf), Tables 10 and 12.

#### Sweden

Sweden's 13 September 2026 election gave Socialdemokraterna 28.02 percent and 99 of 349 seats, Moderaterna 70, and Sverigedemokraterna 62. Vänsterpartiet, Centerpartiet, Kristdemokraterna, Miljöpartiet, and Liberalerna also won seats. The four parties supporting the outgoing government arrangement — Moderaterna, Sverigedemokraterna, Kristdemokraterna, and Liberalerna — totalled 173 seats; the other four totalled 176. That arithmetic does not itself prove a new coalition agreement. Governing consequence: list PR with preference votes produced a closely divided multiparty chamber; cabinet formation still depended on party negotiations and parliamentary confidence rules. Source: [Swedish Election Authority's final 2026 result](https://www.val.se/valresultat-och-statistik/riksdags--region--och-kommunval/valresultat-2026).

#### Romania

Romania's 1 December 2024 parliamentary election gave PSD about 22 percent of the Chamber of Deputies vote and 86 of the 331 seats at that election. Seven parties won ordinary list seats, alongside 19 minority representatives; no party held a majority. The government formed after the election brought together PSD, PNL, and UDMR, with support from the minority group. Governing consequence: thresholds reduced the field without eliminating coalition bargaining; the separately elected presidency did not replace the need for parliamentary support. These are the 2024 election and formation figures, not the current composition of a later cabinet. Sources: [IPU's parliament-supplied seat record](https://data.ipu.org/parliament/RO/RO-LC01/election/RO-LC01-E20241201/) and [Radio România's report of the electoral authority's completed count](https://www.romania-actualitati.ro/news-in-english/centralization-of-parliamentary-election-votes-completed-id202704.html).

### Vote-to-Seat Snapshot Table (Illustrative, Rounded)

The table below is intentionally approximate and decision-oriented. It is designed to anchor pattern recognition, not replace official electoral returns.

| Country | Election cycle | Leading party / bloc vote share | Seat outcome at that election | System translation pattern |
| --- | --- | ---: | ---: | --- |
| UK | 2024 | low-to-mid 30s | large absolute Commons majority | Strong winner bonus under FPTP |
| France | 2024 legislative | no bloc majority vote | fragmented Assembly | Two-round filtering with strategic withdrawals |
| Ireland | 2024 | leading parties in low-mid 20s | no single-party majority | STV spreads representation across multiple parties |
| Germany | 2025 | CDU/CSU 28.5% | 208/630; with SPD 328 | Proportionality shapes arithmetic; political exclusions shape coalition choice |
| Italy | 2022 | centre-right coalition led | majority in the Chamber | Mixed system combines district and list seats |
| Spain | 2023 | largest party low-30s | no governing majority alone | Provincial PR plus regional pivots shape investiture math |
| Netherlands | 2025 | D66 narrowly ahead of PVV, both about 17% | 26/150 each; D66-VVD-CDA total 66 | Seat tie differs from vote tie; minority coalition needs outside support |
| Denmark | 2026 | Socialdemokratiet 21.8% (Denmark proper) | 38/175; former three-party combination 70 | Compensatory PR preserves representation without a coalition majority |
| Sweden | 2026 | Socialdemokraterna 28.02% | 99/349; outgoing support parties total 173 | Party representation and support-bloc arithmetic are separate |
| Romania | 2024 parliamentary | PSD about 22% (Chamber vote) | 86/331 at election | Closed-list PR with thresholds still requires coalition bargaining |

Use this table as a quick conversion lens: when vote concentration is modest but seat concentration is high, the system is usually adding a governability bonus; when both remain fragmented, coalition negotiation is the real executive-selection mechanism.

### Comparative Summary

#### At a Glance

The table compares the ten systems across ballot design, candidate control, proportionality, and local representation.

| Country | Basic style | Voter picks | Who controls candidates | Proportionality | Local link |
| --- | --- | --- | --- | --- | --- |
| UK | FPTP | One candidate | Very strong local-party focus | Low | Very strong |
| France | Two-round | One candidate | Strong party and candidate control | Medium | Strong |
| Ireland | STV | Ranked candidates | Weakest party control of this group | High | Strong-ish |
| Germany | MMP | Candidate + party | Mixed | High | Strong |
| Italy | Hybrid mixed | Usually one ballot | Party-controlled lists plus district races | Medium | Medium |
| Spain | Closed-list PR | One party | Very strong party control | Medium-high, but district-limited | Medium |
| Netherlands | Open-list PR | Party or candidate on list | Party-controlled but with candidate preference | Very high | Weak |
| Denmark | PR with levelling seats | Usually one vote | Moderate party control | Very high | Medium |
| Sweden | Open-list PR | Party or candidate on list | Moderate party control | Very high | Medium |
| Romania | Closed-list PR | Party list | Very strong party control | Medium-high | Medium |

#### What These Systems Feel Like in Practice

These systems differ less in democratic legitimacy than in political texture.

The UK and France emphasise decisive winner selection, but by different methods: plurality versus two-round consolidation.

Ireland emphasises voter choice among candidates, Germany engineered proportional correction, and Italy coalition-first bloc strategy.

Spain and Romania are more party-list-driven, while the Netherlands, Denmark, and Sweden combine strong proportionality with different balances of fragmentation, correction, and voter influence over candidates.

#### The Trade-Offs, Plain English

If you want a super blunt version:

1. FPTP gives you clarity, but it lies about how many people actually supported each side.
2. Runoffs soften the winner-takes-all problem, but they still do not make the result proportional.
3. STV gives voters a lot of choice, but the count is harder to follow.
4. MMP tries to have both local MPs and proportional results, but the machinery gets complicated fast.
5. Closed-list PR makes seat allocation clean, but it gives parties a lot of control.
6. Open-list PR gives voters more say, but it still keeps party logic at the centre.
7. Levelling seats and adjustment seats are the system's way of saying, "Yes, that district result was a bit weird, let's fix it."

That last idea is really the modern European theme. Very few systems are satisfied with pure winner-takes-all anymore. Even when they are not perfectly proportional, they usually try to patch the rough edges.

### Early Warning Indicators for Coalition Stress

If you want to forecast governing durability, watch indicators that move before cabinet collapse headlines show up.

#### 1) Fragmentation Trend

What to watch: whether the effective number of parliamentary parties is rising across consecutive elections.

Why it matters: more relevant parties means more veto points and more complex coalition contracts.

Worsening signal: coalition talks require three or more medium parties with little ideological overlap.

#### 2) Coalition Ideological Distance

What to watch: policy distance on budget rules, migration, labour-market reform, and EU fiscal integration.

Why it matters: broad coalitions can govern, but only if conflict domains are sequenced and bounded.

Worsening signal: repeated public dissent by coalition partners on high-salience files before first budget passage.

#### 3) Minority-Government Dependency Risk

What to watch: number and volatility of external support parties needed for confidence and supply.

Why it matters: minority cabinets can be durable, but only where support norms are institutionalised.

Worsening signal: support parties begin conditioning routine votes on unrelated policy concessions.

#### 4) Regional-Party Pivot Leverage

What to watch: whether regionally concentrated parties are mathematically pivotal to forming or preserving a majority.

Why it matters: pivotal regional actors can extract asymmetric concessions that strain coalition coherence.

Worsening signal: repeated government crises tied to centre-periphery bargaining files.

#### 5) Seat-Vote Distortion Trend

What to watch: whether the vote-seat gap for governing parties is widening over time.

Why it matters: large distortion can increase legitimacy disputes and sharpen opposition mobilisation.

Worsening signal: governing majority persists with declining vote share and rising disproportionality metrics.

#### 6) Intra-Coalition Policy Incompatibility

What to watch: unresolved conflicts in manifesto commitments that cannot be delayed to committee-level compromise.

Why it matters: some disagreements are symbolic; others are cabinet-breaking.

Worsening signal: coalition leaders escalate disputes in public rather than containing them in bargaining forums.

## Technical Analysis Tools

The country descriptions and comparisons show how electoral rules and political choices shape outcomes. This section develops the calculation tools, applies several rules to the same votes, and then connects seat allocation to coalition analysis and a structured risk assessment. The [notation](#notation) is available in the opening for the formulas used here and in the country examples.

### The Math Layer That Usually Gets Hidden

Most primers stop at labels like FPTP, STV, or PR. The practical decisions, though, are often made in the allocation formula details. Two systems can both be called "proportional" and still produce noticeably different outcomes.

Three knobs matter a lot:

1. District magnitude (how many seats are allocated in each district).
2. Thresholds (formal legal thresholds and effective thresholds caused by small district size).
3. Allocation formula (D'Hondt, Sainte-Laguë, largest remainder, and so on).

#### D'Hondt Versus Sainte-Laguë in One Minute

D'Hondt divides party vote totals by 1, 2, 3, ... and assigns seats to the highest quotients. Because the divisor starts at 1 and then increments linearly, larger parties tend to keep appearing near the top.

Sainte-Laguë uses odd-number divisors 1, 3, 5, ... which smooths that advantage and is usually friendlier to mid-sized parties.

That is why two countries with similar vote shares can still end up with different coalition arithmetic.

#### Why District Size Quietly Dominates Outcomes

If a district only has 3 to 5 seats, very small parties are effectively locked out even if there is no strict legal threshold. If a district has 15 to 30 seats, seat conversion is much closer to vote shares.

That is one reason the Netherlands (national district) feels so different from Spain (provincial districts), even though both live in the PR family.

#### Quick Formulas You Actually Use

For STV, the Droop quota is:

$$
\text{Quota} = \left\lfloor \frac{V}{S+1} \right\rfloor + 1
$$

where $V$ is valid votes and $S$ is seats.

For basic disproportionality checking, analysts often track the Gallagher index:

$$
G = \sqrt{\frac{1}{2}\sum_i(v_i - s_i)^2}
$$

where $v_i$ is party vote share and $s_i$ is party seat share.

Higher $G$ means more vote-seat distortion.

#### Worked Example: Gallagher Index in Practice

Suppose an election produces the following national shares:

| Party | Vote share $v_i$ | Seat share $s_i$ | Gap $(v_i-s_i)$ |
| --- | ---: | ---: | ---: |
| A | 40 | 48 | -8 |
| B | 35 | 33 | 2 |
| C | 15 | 12 | 3 |
| D | 10 | 7 | 3 |

Compute:

$$
\sum_i(v_i-s_i)^2 = (-8)^2 + 2^2 + 3^2 + 3^2 = 64 + 4 + 9 + 9 = 86
$$

Then:

$$
G = \sqrt{\frac{1}{2} \cdot 86} = \sqrt{43} \approx 6.56
$$

Interpretation in plain English: a value around 6 to 7 signals a noticeable but not extreme vote-seat distortion. In applied work, the trend over time is often more useful than one isolated value.

#### Worked Example: District Magnitude Sensitivity

Hold votes constant across two district designs:

| Party | Vote share |
| --- | ---: |
| A | 38% |
| B | 31% |
| C | 18% |
| D | 13% |

Now compare likely outcomes:

| Design | Typical seat pattern |
| --- | --- |
| Small districts ($M=4$ to $M=5$) | A and B over-convert; D frequently excluded |
| Larger districts ($M=12$ to $M=20$) | A and B still lead, but C and D convert more reliably |

Why this happens: as district magnitude rises, the effective threshold falls, so smaller parties need less concentrated support to win seats. That one design choice often matters as much as the allocation formula itself.

### Same Votes, Different Parliament: A Worked Comparison

Consider a hypothetical election with four single-member districts, each casting 100 valid first-choice votes. The same 400 votes are used throughout; voters do not change their first choices in response to the rules. This is a controlled illustration, not a simulation of a particular country's complete law.

| District | A | B | C | D | Plurality winner |
| --- | ---: | ---: | ---: | ---: | --- |
| 1 | 42 | 33 | 15 | 10 | A |
| 2 | 42 | 33 | 15 | 10 | A |
| 3 | 42 | 33 | 15 | 10 | A |
| 4 | 26 | 25 | 27 | 22 | C |
| **Total** | **152** | **124** | **72** | **52** | |

The national shares are 38%, 31%, 18% and 13%. With first-past-the-post (FPTP), A wins three seats and C one: A has 75% of the seats on 38% of the votes.

For a two-round illustration, assume only the top two advance and all other voters return, with no changed preferences among finalists. In each of districts 1–3, C's voters split 3 for A and 12 for B, while D's split 2 for A and 8 for B. B wins each runoff 53–47. In district 4, B's voters split 15 for A and 10 for C, and D's split 8 for A and 14 for C; C wins 51–49. The result is B three seats, C one. These invented transfers are necessary inputs, not predictions from the first-round shares. Actual two-round qualification rules can differ.

For list PR, assume no legal threshold and use D'Hondt. Group districts 1 and 2 into one two-seat constituency, and districts 3 and 4 into another. Their totals are respectively (84, 66, 30, 20) and (68, 58, 42, 32). The two highest quotients in the first are 84 and 66; in the second they are 68 and 58. Each constituency elects one A and one B, for A two, B two, C and D none. If all four seats are instead allocated nationally, the four highest quotients are 152 (A), 124 (B), 76 (A divided by 2) and 72 (C): A two, B one, C one and D none.

A compensatory mixed-member example needs extra seats. Keep the four FPTP winners and add four list seats, for an eight-seat chamber. Assume one national party vote with the same totals, no threshold, and that all district winners fit within their national entitlements. The eight highest D'Hondt quotients give A three, B three, C one and D one seats overall. A already holds three district seats and C one, so the list supplies B three and D one. This deliberately simple compensation rule is not a complete account of German electoral law.

| Rule | A | B | C | D | Total seats |
| --- | ---: | ---: | ---: | ---: | ---: |
| FPTP | 3 | 0 | 1 | 0 | 4 |
| Two-round, with the stated transfers | 0 | 3 | 1 | 0 | 4 |
| D'Hondt, two two-seat constituencies | 2 | 2 | 0 | 0 | 4 |
| D'Hondt, one national constituency | 2 | 1 | 1 | 0 | 4 |
| Compensatory mixed-member example | 3 | 3 | 1 | 1 | 8 |

The comparison shows how geography, later preferences, district magnitude and compensation change the result. The eight-seat mixed chamber is larger, so compare seat shares rather than raw counts: A has 37.5% there. Four seats are too few for even national PR to mirror every vote share closely. A different map, transfers, threshold or voter response could change the outcome; no result alone determines the government that subsequently forms.

### Coalition Mechanics and Government Durability

Electoral-system discussions often end at seat allocation, but governing risk shows up one step later in coalition formation.

Three recurring patterns across Europe:

1. Manufactured majority systems (or strong winner bonuses) reduce negotiation cost but can produce weak representational legitimacy.
2. Highly proportional systems improve representational legitimacy but increase coalition transaction costs.
3. Hybrid systems often push complexity into post-election bargaining rules and constitutional practice.

What this means for real-world forecasting:

1. The same seat distribution can produce different cabinet stability depending on party-system fragmentation.
2. Pre-election coalitions (Italy pattern) and post-election coalitions (Netherlands pattern) carry different break risks.
3. Minority government viability depends heavily on confidence-and-supply norms, not only electoral math.

### A Practical Analyst Checklist

When you assess a country's electoral system for policy risk, market risk, or geopolitical context, run this checklist:

1. What is the effective threshold in each district, not just the legal threshold?
2. Is the system compensatory (like MMP) or parallel/hybrid without full correction?
3. Are candidate lists open, closed, or mixed?
4. How concentrated is support geographically for the two largest parties?
5. What does the recent gap between vote share and seat share look like?
6. Is government formation path-dependent on two parties, three parties, or many?
7. What institutional backstops exist when coalition talks fail?

If you answer these seven questions, you usually understand the political-system risk far better than by just naming the electoral model.

### Reusable Political-System Risk Scoring Rubric

This illustrative rubric provides a structured starting point for country comparison, not a validated forecast. Score each dimension from 1 to 5, where 1 is low risk contribution and 5 is high risk contribution. Adding the scores gives each dimension equal weight; that is an analyst's convention, not evidence that the factors are equally predictive. Record the evidence, time period and judgement behind each score so another analyst can challenge or reproduce it.

| Dimension | 1 (Low Risk) | 3 (Medium Risk) | 5 (High Risk) |
| --- | --- | --- | --- |
| Coalition fragmentation risk | Two-party or stable bloc majority norm | Three-party bargaining common | Four-plus pivotal actors with unstable alignments |
| Vote-seat distortion risk | Low and stable distortion trend | Moderate distortion with episodic spikes | High or rising distortion undermining legitimacy |
| Government formation delay risk | Cabinet forms quickly in most cycles | Negotiations often extended | Prolonged deadlock or repeated failed investitures |
| Minority-dependence risk | Majority cabinets are standard | Minority cabinets occasional | Durable dependence on volatile external support |
| Regional pivot risk | Regional parties non-pivotal | Regional parties intermittently pivotal | Regional parties routinely hold formation veto leverage |
| Policy-coherence risk | Governing coalition has tight program overlap | Manageable policy divergence | Recurrent high-salience conflict inside governing bloc |

#### Worked Scoring Example: Hypothetical Spain-Style Profile

The following country, parties, events and numbers are invented; they do not describe Spain or an actual election. Assess formation and early cabinet durability as at **1 December 2026**, using a three-election lookback. The hypothetical chamber has 350 seats, with 176 needed for an absolute majority. Parties A and B hold 120 and 40 seats and form a 160-seat minority cabinet. Regional parties R and S hold 9 and 7 seats; the other parties hold 5, 19, 30 and 120 seats and have publicly ruled out supporting this cabinet. Thus A + B + R + S = 176: each of the four is needed in this stated support arrangement. An abstention or a different voting rule could alter the arithmetic, so this is not a claim that every investiture requires an absolute majority.

The fictional evidence file records that the cabinet formed 70 days after the election, after one failed investiture; a short written agreement with R and S covers the initial confidence vote, while budgets require separate negotiations. The comparable previous assessment recorded a 170-seat A–B cabinet (130 + 40), formed in 40 days without a failed investiture, with a six-seat regional party R providing written support for confidence and budgets. The election before that produced a majority cabinet including a necessary regional party; the previous assessment therefore treated minority cabinets as occasional rather than the norm. In all three invented elections regional parties were necessary to each documented governing majority; no unrecorded alternative coalition is assumed. The fictional vote–seat disproportionality index for the three elections is 7, 8 and 7.5 percentage points, respectively. In both the previous and current assessments A and B shared a core programme but disputed one high-salience territorial policy, with a formal process for resolving it but no resolution yet. The evidence on future party discipline and whether any opposition party would change its position is missing.

For this demonstration, use the table's 1, 3 and 5 descriptions as anchors, with 2 and 4 for a reasoned intermediate judgement; the rules below are local conventions for this case, not universal cut-offs. Another analyst should be able to reproduce the mapping **given these conventions**, or disagree with the conventions explicitly:

1. **Coalition fragmentation — 4.** Four actors are necessary in the documented arrangement; the written confidence agreement limits, but does not remove, uncertainty about later alignment. Between the three-party anchor (3) and unstable four-plus anchor (5).
2. **Vote–seat distortion — 3.** Values of 7–8 are treated as moderate under this example's declared 6–10 convention; they do not show a rising trend. They do not prove a loss of legitimacy.
3. **Formation delay — 4.** One failed investiture and 70 days indicate an extended negotiation, above the 3 anchor; there is not repeated failure or continuing deadlock for 5.
4. **Minority dependence — 4.** The 160-seat cabinet relies on outside votes; confidence is covered but budget support is not guaranteed. This lies above occasional minority cabinets (3), short of evidence that durable support has become volatile (5).
5. **Regional pivot — 5.** R and S together supply the required 16 seats, and regional parties were necessary in all three documented governing majorities. Under the stated exclusions this matches the routine formation-leverage anchor; it does not mean they can veto every policy.
6. **Policy coherence — 3.** A and B disagree on one consequential issue, but share a core programme and an agreed dispute process. Treat the divergence as manageable (3), subject to revision if repeated conflicts defeat that process.

The equal-weight total is **4 + 3 + 4 + 4 + 5 + 3 = 23 out of 30**. The moderate-distortion range and intermediate scores are analyst choices, not a validated scale; the three index values are supplied assumptions, not calculations from election results. Fragmentation, outside support and regional leverage overlap, so adding them can count related evidence more than once. A change in the stated exclusions or voting rule would change the pivotal-party judgement.

Illustrative interpretation, using analyst-chosen bands rather than empirically calibrated cut-offs:

1. Below 12: low formation and durability risk under normal conditions.
2. 12 to 20: manageable but negotiation-sensitive.
3. Above 20: a prompt to examine potentially elevated cabinet-formation and stability risk, especially during economic or territorial stress.

On these illustrative bands, 23 calls for closer examination; it does not establish a probability of cabinet failure or a validated risk category.

To illustrate the review trigger, suppose the previous archived assessment used the **same conventions** and scores `(3, 3, 3, 3, 5, 3)`, totalling 20. The current score of 23 is three points higher: fragmentation, delay and minority dependence each rose by one. The 70-day negotiation and failed investiture support the delay revision; the new narrower confidence-only agreement and four-party pivotal arrangement motivate the other two. Regional leverage, distortion and policy coherence are unchanged in this hypothetical record. The increase triggers review under the rule below; it does not prove that failure became more likely. If a reader instead judges the written agreement sufficiently stabilising to keep minority dependence at 3, the total is 22 and the increase is two, so this numerical trigger would not fire. The unresolved budget negotiation would still warrant qualitative monitoring. In a real analysis, retain the previous evidence and disputed scores rather than silently replacing them.

How to use this in practice:

1. Track score trends across election cycles using consistent definitions, not just one snapshot; document missing information and disagreements.
2. Pair score moves with institutional events (investiture failures, budget defeats, coalition exits) and explain which developments changed the assessment.
3. As an illustrative review trigger, investigate an increase of 3 or more points cycle-on-cycle. This threshold is not calibrated: a score change can reflect a revised judgement or better information, and does not itself measure a change in failure probability.

Research on [minority-government support agreements](https://ucrisportal.univie.ac.at/en/publications/stability-of-minority-governments-and-the-role-of-support-agreeme/) distinguishes minority cabinets with and without support partnerships; such findings motivate examining agreement design but do not validate this example's scores or thresholds. Before using the rubric for decisions, define the outcome and time horizon of interest, then test the scoring rules and any proposed weights or triggers against comparable historical cases, including cases where the warning did not precede a failure and failures it missed. Adjust the rules for the context and check them on cases not used to choose the rules. A small or biased sample limits what such a test can establish; retain qualitative evidence and uncertainty alongside the score.

## Conclusion

### Main Takeaway

European electoral systems are not cosmetic variations on one model. They are different institutional choices about representation, governability, and accountability.

The practical way to read the map is to ask three questions at once:

1. How proportionally does the system convert votes into seats?
2. How expensive is coalition formation under that conversion logic?
3. For an EU member state, how might government formation change its EU bargaining position? For the UK, how might it change external EU-UK relations?

Viewed that way, the country differences stop looking random. Majoritarian systems buy decisiveness at the cost of proportionality. Proportional systems buy representativeness at the cost of negotiation complexity. Hybrid systems split the difference and push trade-offs into institutional detail.

For analysis, the useful endpoint is not choosing a "best" system. It is identifying which political behaviour each design systematically rewards, and what that implies for policy stability, coalition durability, and, where relevant, EU or external EU-UK negotiations.

## Further Reading

- [International IDEA Electoral System Design Database](https://www.idea.int/data-tools/data/electoral-system-design): comparative descriptions of electoral rules and country-level design choices.
- [ACE Electoral Knowledge Network](https://aceproject.org/): practical reference material on electoral systems, administration, and comparative terminology.
- [European Parliament: national electoral rules](https://www.europarl.europa.eu/at-your-service/en/be-heard/elections): official context for European Parliament elections, kept separate from the domestic systems analysed here.
- [Gallagher index overview](https://www.tcd.ie/Political_Science/people/michael_gallagher/ElSystems/): Michael Gallagher's explanation of the disproportionality index used in the worked example.
- [D'Hondt method](https://www.europarl.europa.eu/elections2024/en/how-to-vote/): an official worked context for proportional seat allocation and party-list elections.
