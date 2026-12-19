# Independent inventory trial review

This preserves the independent reviewer’s scratch report as tracked experimental evidence. It is not a publication audit matrix.

At 0dd2d21, source read completely in 1–90, 91–170, 171–245; full brief (87 lines) and case (14 lines) inspected. The R simulation allocated `numeric(max(test$day) + 6)` at source line 168 while accepting `days` as an argument. Larger lead times could extend the vector with missing entries and make subsequent position and costs missing. The primary C4 scenario route therefore failed. C3's quantity comparison was thin and its unexplained differentiation exceeded the stated prerequisites. The outline followed inputs, policy, simulation, case, diagnosis, stress and practice, with no confirmed structural blocker. PDF pages 5–10 were visually sampled; prior clipped ax.set and figure-in-listing problems had been corrected. HTML interaction remained untested. This did not complete every skill-mandated adversarial challenge.

At de5ecdc (source 296abbd), inspected changed source and scripts. R now allocates `max(test$day) + days`, and both languages add an eight-day scenario. Frozen examples were independently run in isolated `localhost/primers-python-data:2.3.3` and `docker.io/rocker/tidyverse:4.6.2` containers. Both exited 0 and returned eight-day cost £929.85, 21 backlog days, 8 orders and fill rate about 0.668; Python reported 740/1,107 filled. R's displayed cost rounded to £930. This verifies the specific prior eight-day failure is addressed, not all possible inputs. The revised C3 compares 141 and 270 unit costs with assumptions and uses a balancing explanation rather than requiring differentiation. PDF pages 2 and 6 were rasterised and inspected; the updated graph was visible on page 6, without the prior listing interruption. These are scoped observations, not a full new render or content audit. HTML tabs, keyboard interaction, no-JavaScript rendering, full revision-bound matrix challenge, and all other changed PDF pages were not independently inspected. No release-readiness pass is asserted.

## Final content and outline review at de5ecdc

Read complete source 1–90, 91–170, 171–247 in separate untruncated batches and entire brief and case. Source revision 296abbd; reviewed complete commit de5ecdc. Reader promise is a provisional single-item stock policy and its service and cost, with no operations research prerequisite; exclusions are explicit at lines 3–5. Full case R1 is primary.

- C1 verified for this scope: 9–17 explains censored sales and position, 43 and 226 apply the distinction and 226–228 state missing-request and lead-time limitations. Challenge: if 20 requested, 15 fulfilled, sales-only history misses five; use requests, stockout indicators and external evidence for unrecorded demand. Reader can recognise why sales alone is unreliable, but cannot reconstruct unrecorded requests without assumptions.
- C2 verified for this scope: 23–29 explain mean, variance and buffer, 27 and 232 apply 4- and 6-day thresholds and recognise independence and random-lead-time limits. Challenge: with mean 10, SD 3 and six days the stated 95% normal threshold rounds to 73, not the four-day 50. It is not a fill-rate guarantee or random-lead-time estimate.
- C3 verified for the stated illustrative scope: 31 compares 141 and 270 units with annual ordering and holding terms and constraints; 45 identifies the chosen weekly Q as a convention rather than optimum. Challenge: with D=3,650, K=50, h=5, Q=270 costs roughly 676+675 annually versus 1,294+353 at Q=141. This excludes shortage and safety-stock cost and does not establish a production optimum.
- C4 verified for the exhibited scenarios: 35–47 define timing and cost/service interpretation; 84–142 and 166–221 implement examples; 232–242 identify scenario and operational limits. Challenge: for a received order, backlog must be served before new immediate fills and outstanding stock counted before ordering; 43 and 234 explain the ledger and priority. Both scripts executed independently in available containers as documented above, including the eight-day fix. Same-output translations do not alone prove simulation correctness or untested input behaviour.

Outline boundaries: retain records→policy (9–21) because position feeds the trigger; retain policy→simulation (23–35) because the policy requires outcome evaluation; retain simulation→case (35–47) to move from conventions to reproducible data, although consolidating them could bring trace and abstraction closer; retain case→diagnosis (43–47,224–228) as a reflection on why case inputs can mislead, though earlier placement could reduce backtracking; retain diagnosis→stress (226–234) as a change from input reliability to consequence testing; retain stress→practice (234–242) as shift to operational monitoring; retain practice→further reading (240–247) as navigation to sources. Sections have distinct jobs, with no substantive structural blocker identified. A worked-data table would make the case more accessible but the provided CSV and trace support its bounded promise.

The complete Python and R source fences match their standalone scripts byte-for-byte after whitespace trimming. The generated five-scenario plot was visually inspected in PDF page 6 at this revision; initial full-source reading and complete boundary review do not replace HTML/browser accessibility or full visual QA. No tracked audit matrix has been written; this scratch record is evidence for the coordinator, not a release artefact. Content pass for the bounded trial and structure pass based on reviewed evidence; release not-ready because HTML tab interaction/keyboard/no-JavaScript and complete current render QA remain unverified, the tracked checkpoint remains explicitly incomplete, and the trial is not authorised for publication. Reference pages were opened in prior review; no exhaustive claims/source reproduction. No general reliability inference.

## Independent render checks at 19adbaa

An independent reviewer ran `maintenance/scripts/render_qa.py
primer_inventory_replenishment` in an isolated `git archive` snapshot of
`19adbaa`: exit 0. The archive was extracted into a separate repository, so the
report's Git revision `e4c1b87` and untracked-tree listing describe the
container repository, not the snapshot's source provenance. The reviewer
inspected all 11 PDF pages rasterised at 85 dpi and found no obvious clipping;
this is a visual sampling at that resolution, not an accessibility audit. The
report records Pandoc 3.11, Poppler 25.12.0 and image
`localhost/primers-pandoc@sha256:239428f1d61de725be479c72ada0bbe146a313791ee2d68333114b6c623ad771`.
HTML code-tab interaction, keyboard and no-JavaScript behaviour remain
unverified. PDF tagging and reading order were not assessed.

The coordinator ran `just lint-md` on the trial source, brief, case and this
audit: exit 0 with zero reported issues, at the pre-update audit revision.
`just lint-links primer_inventory_replenishment/primer_inventory_replenishment.html`
passed offline with zero reported issues; this does not check remote links.
