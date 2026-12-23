---
title: "PVWatts Calculator: Use 9.6 kW Systems to Estimate Solar Output"
date: 2026-07-20T23:30:17.811970+00:00
lastmod: 2026-11-16T16:00:00Z
draft: false
description: "Learn how to use PVWatts calculator to estimate your solar panel system's energy production and savings with real-world examples."
image: "/img/heroes/11645008.jpg"
categories: ["Solar Planning Tools"]
tags: ["production estimates", "system sizing"]
author: "Solar Home Planner Editorial Team"
author_slug: "editorial-team"
author_title: "Editorial team"
author_bio: "Solar Home Planner Editorial Team is the single byline for every article on Solar Home Planner. Articles are drafted with AI writing tools from public sources, pass an automated accuracy check, and are maintained by the site owner; the process is explained in our editorial standards."
slug: "pvwatts-calculator-how-to-use"
affiliate_disclosure: true
faqs:
  - q: "How accurate is PVWatts compared to actual system performance?"
    a: "NREL's own validation studies show PVWatts estimates within 5-10% of measured output for well-characterized systems. Larger errors usually trace back to incorrect tilt/azimuth inputs or underestimated shading losses, not the model itself."
  - q: "Should I use PVWatts or my installer's proprietary software?"
    a: "Use both, and compare them. Aurora Solar and Helioscope are the two main installer tools; they add shade modeling PVWatts can't do. But if an installer's output deviates more than 10% from PVWatts with no clear explanation, that's worth pressing on."
  - q: "What solar resource number is considered good for residential solar?"
    a: "Generally, 4.5 kWh/m²/day or above is considered a solid solar resource. Anything above 5.5 is excellent. Below 3.8 (parts of the Pacific Northwest, upper Midwest in winter-heavy climates) doesn't make solar unworkable, but the payback period extends noticeably."
  - q: "Does PVWatts account for the 25-year production warranty on panels?"
    a: "No. PVWatts models a snapshot year, not degradation over time. For lifetime production estimates, you need to apply a 0.5%/year degradation factor manually in your spreadsheet, or use NREL's SAM tool, which has a built-in degradation model."
  - q: "Can I use PVWatts to size a ground-mount system?"
    a: "Yes, and it's actually easier than rooftop sizing because you can set tilt and azimuth to true optimal values. Enter your desired system size, set azimuth to 180°, tilt to your latitude, and use 14% losses as a starting point. Ground-mount systems often have lower losses than rooftop because of better airflow and no racking penetration issues."
---

Most solar calculators are glorified guessing games dressed up with satellite imagery. PVWatts, built and maintained by the [National Renewable Energy Laboratory (NREL)](https://www.nlr.gov/), is different: it's the tool utilities, engineers, and state incentive programs actually use to verify production claims. And most homeowners either skip it entirely or punch in one number and trust whatever comes out.

This mistake can cost money. A homeowner might be quoted a 9.6 kW system with a 14,200 kWh/year production estimate. Running PVWatts for the same address and [system size](/diy-solar-panel-system-sizing/) could show output at 16,800 kWh instead. The gap suggests the installer either misconfigured the tilt or padded the system size to hit a higher sale price. PVWatts can catch this discrepancy in about eight minutes.

Here's what you actually need to know to use this tool correctly.

<div class="kt" style="margin:26px 0;padding:18px 22px;border:1px solid var(--border,#e7e5e4);border-left:4px solid var(--accent,#4338ca);border-radius:12px;background:var(--surface2,#f8fafc)"><div style="font-size:.72rem;font-weight:700;letter-spacing:.09em;text-transform:uppercase;color:var(--accent,#4338ca);margin-bottom:8px">Key takeaways</div><ul style="margin:0;padding-left:1.15em"><li style="margin:5px 0">PVWatts is NREL's free, publicly available solar production calculator used by utilities and installers, not just homeowners.</li><li style="margin:5px 0">A south-facing roof at a tilt equal to your latitude is the baseline; every degree of deviation costs you measurable output.</li><li style="margin:5px 0">The default DC-to-AC derate factor (0.86) is reasonable for new systems but may be too optimistic for systems over 8-10 years old.</li><li style="margin:5px 0">PVWatts uses 30-year average weather data (TMY3 or TMY4), so a single bad weather year won't tank your estimate.</li><li style="margin:5px 0">Always run PVWatts before accepting a contractor's production guarantee; discrepancies over 10% deserve an explanation.</li></ul></div>

## What PVWatts Actually Does (and Doesn't Do)

PVWatts Version 8, the current iteration as of July 2026, models hourly solar irradiance data drawn from NREL's Typical Meteorological Year datasets (TMY3 and TMY4, depending on location). It runs those hourly figures through a fairly complete performance model that accounts for [panel efficiency](/solar-panel-efficiency-ratings-explained/) degradation with temperature, inverter conversion losses, wiring resistance, shading from horizon angles, and more. The output is an estimated annual energy production in kilowatt-hours, along with a monthly breakdown.

What it doesn't do: [shade analysis](/shade-analysis-tool-for-solar/) from actual trees and structures on your specific property. That requires a site-specific tool like Solmetric SunEye or Aurora Solar's shade import feature. PVWatts lets you input a shading derate, but you have to calculate or estimate that separately. The steps below show how.

It also doesn't model battery storage. If you're sizing a system for self-consumption with a Tesla Powerwall 3 or a Panasonic EverVolt, PVWatts gives you the generation side only.

## The Step-by-Step Walkthrough

Go to pvwatts.nrel.gov. You'll see a map and an address bar. Type in your exact street address. This matters: PVWatts pulls the nearest TMY weather station and your exact roof coordinates. Estimates can differ by 4-6% between using a ZIP code and entering the actual street address, especially in hilly areas where nearby weather stations vary.

**Step 1: Confirm your weather station.** After you enter your address, PVWatts shows you which weather data station it's using and your annual average solar resource in kWh/m²/day. For context, Phoenix, AZ runs around 5.5-6.0. Seattle hovers closer to 3.7-4.0. Boston lands around 4.3. If your station looks wildly off (like it's pulling data from 60 miles away in a different climate zone), click "Change weather data source" and select a closer option if one's available.

**Step 2: System info.** This is where most people get it wrong.

- *DC System Size (kW):* This is your panel array's total rated output in kilowatts under standard test conditions (STC). If you're getting quotes for a 10 kW system, enter 10. Don't confuse this with AC output.
- *Module Type:* Choose Standard (monocrystalline or polycrystalline silicon), Premium (high-efficiency mono like Panasonic HIT or REC Alpha), or Thin Film. Most residential installs in 2026 use Standard or Premium. Choose Premium if your quote lists high-efficiency panels such as Maxeon or REC, and check the module spec sheet if you are unsure which category applies.
- *Array Type:* Fixed (roof-mounted), 1-axis tracking, 2-axis tracking. Residential is almost always Fixed.
- *System Losses (%):* Default is 14.08%. This is the composite of wiring, connections, light-induced degradation, nameplate errors, age, availability, and shading. More on this in a minute.
- *Tilt (degrees):* Your roof pitch. A 5/12 pitch is 22.6 degrees. A 6/12 is 26.6. A 7/12 is 30.3. If you don't know yours, measure it or look at your home inspection report.
- *Azimuth (degrees):* Compass direction the array faces. True south is 180°. East is 90°, west is 270°.

**Step 3: Adjust system losses honestly.** The default 14.08% is reasonably accurate for a new, unshaded system. If you have partial shading from a chimney or dormers and you don't have microinverters or power optimizers, bump this up. Light shading adds a modest loss; moderate shading (a nearby tree that covers part of the array for a couple hours) can add considerably more. For a string inverter system with partial shading, a total in the 18-20% range is a sensible conservative input, since one shaded panel can drag down the whole string. Run PVWatts at the default and at your adjusted figure to see the range.

**Step 4: Read the output.** PVWatts returns annual kWh production plus a month-by-month table. Cross this against your actual 12-month electricity usage (available on your utility bill or account portal). If the solar estimate covers 90%+ of your annual usage, you're probably right-sized. Under 80%, ask your installer why.

## The Numbers That Actually Move the Needle

Azimuth and tilt have more impact than most salespeople admit. A south-facing array tilted near your latitude is usually close to the best yearly output in the US. Southeast or southwest costs a little, due east or west costs more, and a flat array loses more the farther north you are. The exact loss depends on your address, so run your own numbers instead of trusting a rule of thumb.

The real surprise is how much temperature matters. High-efficiency panels like the REC Alpha 430W have a lower temperature coefficient (-0.26%/°C) than generic poly panels (-0.40%/°C). In Phoenix summers where rooftop temps regularly exceed 65°C, that difference adds up to 200-400 kWh annually on a mid-sized system, worth $40-80 at typical Arizona rates. PVWatts handles this automatically based on module type selection, which is why choosing "Premium" for high-efficiency panels isn't just flattery.

## Comparing Key Input Scenarios

The quickest way to see what your roof is worth is to run the same address several times and change one input at a time. Keep the system size fixed and write down the yearly kWh from each run.

| Run | Tilt | Azimuth | System losses | What it tells you |
|---|---|---|---|---|
| 1. Best case | Your latitude | 180° (south) | 14% | The most this system size can make at your address |
| 2. Your roof | Your roof pitch | Your roof direction | 14% | What direction and pitch cost you |
| 3. Your roof with shade | Your roof pitch | Your roof direction | 18% to 25% | What trees or a chimney cost you |
| 4. Other roof face | That pitch | That direction | 14% | Whether splitting the array makes sense |

Subtract run 2 from run 1 and multiply by your electric rate. That is the yearly cost of your roof's direction. Do the same with runs 2 and 3 to see what trimming a tree could be worth.

## The Derate Factor: Where Honest Math Gets Uncomfortable

The DC-to-AC derate factor is PVWatts' shorthand for all the real-world losses between what your panels produce and what your meter sees. NREL provides a component-by-component breakdown tool in the "Advanced" losses section if you want to get specific.

The default 14.08% assumes new equipment with no degradation. But panels degrade roughly 0.5% per year (the [Solar Energy Industries Association (SEIA)](https://www.seia.org/) cites this as the industry-accepted baseline for tier-1 manufacturers). By year 10, your system is running at about 95% of original capacity, which translates to roughly 0.5 percentage points of additional annual loss. For a 10-year payback period calculation, ignoring degradation overstates your lifetime production by about 3%.

The lesson: use default losses for comparing systems or auditing a contractor's quote, but for your own financial modeling, add 1-2% to system losses to stay conservative.

## Validating a Contractor Quote

Here's the workflow recommended before signing anything:

Run PVWatts at your address with the exact system size, panel type, tilt, and azimuth your contractor specified. Compare their annual production estimate to PVWatts' output. A well-configured quote should be within 5-8% of PVWatts. Under-estimates suggest the contractor is sandbagging (setting low expectations so they look good), which is actually a minor red flag for system sizing integrity. Over-estimates above 10% deserve a direct question: "What are you inputting for system losses, and why is it different from NREL's default?"

A made-up example shows how the check works. Say PVWatts returns 16,000 kWh a year for your address and the quote says 14,000. The quote is 12.5% lower. Ask which system-loss percentage the installer used, enter that number in PVWatts, and run it again. If the two now match, the gap was only a more cautious loss setting. If they still differ, ask about tilt, azimuth and shading next.

Check the monthly table too, not only the yearly total. In the northern US, December and January are the weakest months, and a quote that shows only the annual figure hides that.

If you want to go deeper on the installation side of things, NREL's own [PVWatts documentation](https://pvwatts.nlr.gov/pvwatts.php) has the full technical methodology, and it's actually readable. A good solar DIY guide can walk you through translating those outputs into a full system design.

{{< ib "decide" />}}

## Sources

- [NREL PVWatts Calculator](https://pvwatts.nlr.gov/): Official tool with TMY3/TMY4 weather data documentation and methodology notes
- [NREL System Advisor Model (SAM)](https://sam.nlr.gov/): More detailed performance modeling for those who want to go beyond PVWatts' inputs
- [Solar Energy Industries Association (SEIA), 2026 Solar Market Insight](https://www.seia.org/): Industry benchmark data including panel degradation rates and installation trends
- [NREL/SunSpec/PNNL (2018), Best Practices for Operation and Maintenance of Photovoltaic and Energy Storage Systems, 3rd Ed.](https://docs.nlr.gov/docs/fy19osti/73822.pdf): NREL-hosted O&M best practices guide for PV and storage systems.
- [NREL (2008), Users Manual for TMY3 Data Sets](https://docs.nlr.gov/docs/fy08osti/43156.pdf): Official documentation of Typical Meteorological Year data sets and how they are constructed

---

*Photo: [Trinh Trần](https://www.pexels.com/@trinh-tr-n-191284110) via Pexels*
