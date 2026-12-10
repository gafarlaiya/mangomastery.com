# -*- coding: utf-8 -*-
"""English guides for mangofarming.in. Every factual claim is tied to an institutional source listed in extra_src.
Rules: no pesticide doses are copied (labels and state university/KVK decide); banned or restricted products are not named;
varieties not covered by a source are said to be not covered (Kesar in particular)."""

UPDATED_EN = "1 December 2026"
EN_GUIDES = []
def E(**k): EN_GUIDES.append(k)

NHB = lambda n, t: (t, f"https://www.nhb.gov.in/pdf/fruits/mango/{n}.pdf")
TNAU = ("TNAU Agritech Portal: Mango", "https://agritech.tnau.ac.in/horticulture/horti_fruits_mango.html")
LABEL = "Pesticide and fertilizer doses on this page are deliberately not given. Follow the product label and your state agricultural university or KVK recommendation."

# ------------------------------------------------------------------ flowering
E(slug="flowering", gu="flowering", img="flowering.webp", alt="Mango panicles in flower on a Kesar tree",
  title="Mango Tree Not Flowering? Causes and What to Do | Mango Farming",
  h1="Why your mango tree flowers poorly, and what to do about it",
  desc="Main reasons for poor mango flowering: immature shoots, irrigation too late in the year, cloudy or rainy weather, an exhausted tree. A month-by-month list from June to January.",
  answer="Mango flowers on shoots that grew during the monsoon and hardened (turned dark green and firm) before the cold season. For bearing trees, three things matter most: stop frequent irrigation in the months before flowering, open up crowded canopies so light reaches inside, and feed the tree properly after harvest.",
  body="""
<h2>When does mango flower?</h2>
<p>In Gujarat, Kesar usually flowers between December and February, a little earlier or later on the coast, in South Gujarat and in Saurashtra. Cool nights and dry weather help.</p>
<p>The flowers come on shoots that pushed out as new growth in the monsoon and matured by October-November. NHB notes that a shoot flowers when its growth has stopped at least 4 months before blossoming, and that shoots from late-monsoon flushes generally do not flower in the same season. So preparation for flowering actually begins in June-July, straight after harvest.</p>

<h2>Why flowering is poor: what you see and what it usually means</h2>
<table><thead><tr><th>What you see</th><th>Likely cause</th></tr></thead><tbody>
<tr><td>New reddish tender leaves instead of flowers</td><td>Irrigation continued in Oct-Dec, unseasonal rain, or the flush came late and did not mature</td></tr>
<tr><td>Flowers on outer branches, nothing inside</td><td>Crowded canopy, light does not reach the inside</td></tr>
<tr><td>Heavy crop last year, little flowering this year</td><td>Stored reserves used up; see <a href="/en/guides/alternate-bearing/">alternate bearing</a></td></tr>
<tr><td>Whole tree pale, leaves yellow, branches drying</td><td>Root, soil or trunk problem; see <a href="/en/guides/drying-trees/">drying mango trees</a></td></tr>
<tr><td>Short, bunched, stunted panicles</td><td>Often seen after years of heavy paclobutrazol use; see <a href="/en/guides/cultar/">Cultar (paclobutrazol)</a>. Distorted thick-stalked panicles can also be <a href="/en/guides/mango-disorders/">malformation</a></td></tr>
</tbody></table>

<h2>What to do, month by month</h2>
<h3>June-July (after harvest)</h3>
<ul><li>Cut dry, diseased and crowded inner branches.</li><li>Apply organic manure and fertilizer according to a soil test. The monsoon flush grows on this feed.</li></ul>
<h3>August-September</h3>
<ul><li>Protect the new flush. Leaf-eating caterpillars and thrips weaken it. TNAU suggests thinning crowded terminals to two healthy shoots in August-September.</li></ul>
<h3>October-November</h3>
<ul><li>Taper off irrigation in bearing trees. NHB advises avoiding frequent irrigation for 2-3 months before the flowering season. See <a href="/en/guides/mango-irrigation/">mango irrigation</a>.</li><li>Keep young, non-bearing trees on the schedule they need.</li></ul>
<h3>December-January</h3>
<ul><li>Check daily for hoppers and powdery mildew once panicles emerge. See <a href="/en/guides/hopper-powdery-mildew/">hopper and powdery mildew</a>.</li><li>Do not irrigate bearing trees until fruit set.</li></ul>
<p>If a tree has not flowered by February, TNAU lists foliar sprays of urea or potassium nitrate as an option. Confirm the rate and timing with your KVK before using them.</p>

<h2>Flower length and fruit set</h2>
<p>A long healthy panicle looks good, but fruit set also depends on pollination, weather and pests. Bees and flies pollinate at full bloom, so avoid insecticide sprays at that time.</p>
<p>Some trees in flower while others have already set fruit? See <a href="/en/guides/uneven-flowering/">uneven mango flowering: why it happens and what to do</a>.</p>
""",
  faq=[("When should I stop irrigation to get mango flowering?", "For bearing trees, taper off from about October and avoid frequent irrigation in the 2-3 months before flowering (NHB). Keep irrigation off until fruit set. On very sandy soil, or if the tree is weak, ask your KVK."),
       ("Why did my mango tree put out leaves instead of flowers?", "Irrigation during the cold season, unseasonal rain, or a flush that came late and did not harden can all push the tree to grow leaves instead of flowering."),
       ("Does every branch flower?", "No. Branches that fruited recently, or whose shoots did not mature, flower less. This is why post-harvest care matters."),
       ("Does this apply to Kesar?", "The shoot-maturity principle is general. The NHB and TNAU figures cited here are not specific to Kesar, so match timing to what your own orchard does and to your KVK's advice.")],
  updated="2026-12-01",
  extra_src=[NHB("man004", "NHB: Mango harvesting and flushes"), NHB("man006", "NHB: Mango irrigation"), TNAU])

# ------------------------------------------------------------------ uneven flowering
E(slug="uneven-flowering", gu="uneven-flowering", hi="uneven-flowering", img="flowering.webp", alt="Mango trees in one orchard at different stages of flowering and fruit set",
  title="Mango Flowering Uneven in the Orchard? Causes and What to Do | Mango Farming",
  h1="Mango flowering coming early on some trees and late on others? Why it happens and what to do",
  desc="Some mango trees in flower, some at fruit set, some with small fruit? Why flowering is uneven in one orchard, what it costs you at spray time and harvest, and how to bring the orchard together.",
  answer="When one orchard has flowers on one tree, fruit set on the next and small fruit on a third, protecting one stage harms another, and harvest turns difficult later. The reason is that shoots on different trees and branches matured at different times, because they got uneven nutrition, water and light. To bring the orchard together: prune and feed all trees alike after harvest, stop irrigation on all bearing trees together before flowering, and support the whole orchard. Thousands of growers report that Immunity Mango Special and Immunity Gold sprays helped their whole orchard flower together; these are their own experiences, not a guarantee.",
  body="""
<h2>What uneven flowering looks like</h2>
<p>Walk through the orchard and you may find panicles still coming on one tree, fruit set going on in the next, and marble-size fruit on a third. Even on a single tree, one side can be in flower while the other side is already setting fruit. This is uneven, or staggered, flowering. It is common where trees were pruned at different times, where some blocks got more water or feed than others, or where a late rain pushed a second flush on part of the orchard.</p>
<p><b>Question growers ask:</b> What should I do if flowering comes early on some trees and late on others?<br><b>The short reason:</b> the tree gets the nutrients it needs in uneven amounts, so shoots and panicles come at different times.<br><b>The short answer:</b> bring the whole orchard to the same stage together, which starts after harvest.</p>

<h2>Why mango flowers earlier on some trees and later on others</h2>
<p>A mango flowers on shoots that grew after harvest and then matured. NHB notes that a shoot flowers when its growth stopped at least four months before flowering, and that shoots from late flushes generally do not flower in the same season. So a tree or branch whose shoots matured early flowers early, while one that flushed late, or kept making leaves because it had water and nitrogen, flowers late or not at all. The real cause is almost always uneven shoot maturity.</p>
<table><thead><tr><th>What you see in the orchard</th><th>What it does to flowering</th></tr></thead><tbody>
<tr><td>Nutrients reach trees unevenly: too much on some, too little on others</td><td>Shoots on weaker trees mature late and flower after the rest</td></tr>
<tr><td>Different pruning dates or severity</td><td>New flushes start at different times, so shoots mature at different times</td></tr>
<tr><td>Uneven irrigation, a wet corner or a leaking line</td><td>Trees that stay wet keep making leaves while their neighbours go to flower</td></tr>
<tr><td>Dense canopy in one block</td><td>Shaded shoots mature later</td></tr>
<tr><td>Heavy crop on some trees last year</td><td>Tired trees flush late; see <a href="/en/guides/alternate-bearing/">alternate bearing</a></td></tr>
<tr><td>Unseasonal rain or a warm spell</td><td>Part of the orchard answers with new leaves instead of flowers</td></tr>
</tbody></table>

<h2>How temperature, water and shoot age set the timing</h2>
<p>Three things decide when a mango shoot flowers: how cool the nights are, how much dry stress the tree feels before flowering, and how old its latest shoots are. When these differ from tree to tree or block to block, flowering becomes staggered.</p>
<table><thead><tr><th>Factor</th><th>What research and advisories report</th><th>What it means in your orchard</th></tr></thead><tbody>
<tr><td>Cool nights and warm days</td><td>Low night temperatures promote mango flowering and high day temperatures can hold it back (CSIRO). Shoots whose growth matured before winter tend to make flowers, while those that mature later tend to make leaves.</td><td>In a warm winter, some trees flower and others wait. Blocks that are cooler at night (open, low-lying) and blocks that stay warm (sheltered, shaded) can flower at different times, so watch them separately.</td></tr>
<tr><td>Dry stress before flowering</td><td>ICAR-CISH describes water stress as part of the signal that induces flowering, and NHB advises avoiding frequent irrigation for 2 to 3 months before the flowering season. In a trial in northern Australia, withholding irrigation increased the number of shoot tips that flowered.</td><td>Trees in a wet corner or on a leaking line keep making leaves while the rest go to flower. Stop irrigation on the whole block together, and fix leaks.</td></tr>
<tr><td>Winter rain and temperature swings</td><td>A study of mango varieties in South Gujarat found that extended rainfall delayed flower bud differentiation, and temperature swings during panicle initiation hurt it.</td><td>Late rain can set back the trees that were about to flower and leave others ahead. After rain, check each block separately.</td></tr>
<tr><td>Age of the last shoot</td><td>ICAR work on Dashehari notes that shoots need to be about 4 months old before they flower. Researchers also report that uneven vegetative growth inside a tree canopy leads to uneven, irregular flowering.</td><td>A tree that flushed in September and one that flushed in July are not ready on the same day. One uniform flush after harvest is the best protection.</td></tr>
<tr><td>Pruning and growth regulators</td><td>In ICAR trials on Dashehari, post-harvest pruning together with a growth regulator gave more uniform flowering, and tip pruning is the usual way researchers synchronise flushes.</td><td>Prune all trees together after harvest. Ask your KVK before using any growth regulator. We do not give doses.</td></tr>
</tbody></table>
<p class="small">Timing differs by variety and region, and most of this research is on varieties other than Kesar, so use it as a guide and match it to what your own orchard does.</p>

<h2>Why uneven flowering is expensive</h2>
<p>Protecting one stage can hurt another, because one spray or one watering cannot fit three stages at once:</p>
<table><thead><tr><th>Stage on the tree</th><th>What it needs</th></tr></thead><tbody>
<tr><td>Flowering (panicles out)</td><td>Protect from hoppers and powdery mildew; no irrigation until fruit set; no sprays at full bloom so bees and flies can pollinate</td></tr>
<tr><td>Fruit set (pea size)</td><td>Light, regular irrigation restarts; watch hoppers and fruit drop</td></tr>
<tr><td>Small fruit (marble size)</td><td>Steady moisture, protection from hoppers, watch fruit drop</td></tr>
</tbody></table>
<p>Water a block for the fruit and you push the flowering trees next to it into leaf. Spray insecticide for the hoppers on a flowering tree and you may hit open flowers on another. Harvest then comes in several rounds, with more labour, uneven fruit size and uneven maturity.</p>

<h2>What to do: bring the orchard together</h2>
<p>The aim is not to force flowers. It is to get every tree to the same stage at the same time. These are the steps that matter, in order:</p>
<ul>
<li><b>After harvest (June to July):</b> prune all trees at the same time and in the same way, and clear dead and crowded wood.</li>
<li>Feed every tree on the same schedule, using compost or manure and the soil test, so no block lags behind.</li>
<li><b>August to September:</b> protect the new flush, because the flush you get now decides which shoots can flower. Fix wet or dry corners in irrigation.</li>
<li><b>October to November:</b> stop irrigation on bearing trees at the same time across the orchard (NHB advises avoiding frequent irrigation in the months before flowering). Give no nitrogen. Check that the leaves on the new shoots are dark green and firm.</li>
<li><b>December onward:</b> look at every block each week. If the orchard is already staggered, treat blocks by stage, with a separate plan for the flowering block, the fruit set block and the small fruit block. Never spray at full bloom.</li>
</ul>
<p>More detail: <a href="/en/guides/flowering/">why mango flowers poorly</a>, <a href="/en/guides/fruit-drop/">mango fruit drop</a> and <a href="/en/guides/hopper-powdery-mildew/">hopper and powdery mildew</a>.</p>

<h2>Where Immunity Mango Special and Immunity Gold fit</h2>
<p>Growers who used Immunity Mango Special and Immunity Gold sprays as part of their care have told us that their whole orchard started flowering together, instead of tree by tree. Thousands of farmers have shared experiences like this. These are the farmers' own experiences, not a promise. Results depend on the variety, the weather, the health of the trees and the care they get, and no product replaces good pruning, water and feeding. Use any product as per its label.</p>

<h2>Quick check for your orchard today</h2>
<p>What is the condition of the leaves and panicles in your orchard right now? Is the whole orchard at the same stage, or are some trees in flower while others have set fruit? Send a photo on WhatsApp and our team will tell you what to check.</p>
""",
  faq=[("Why does my mango orchard flower at different times?", "Because the shoots on different trees and branches matured at different times. Uneven nutrition, water, pruning dates, shade and last year's crop load all change when a shoot matures, and mango flowers on mature shoots."),
       ("Can I make all my mango trees flower together?", "You can get closer by pruning all trees together after harvest, feeding them alike, fixing uneven irrigation, and stopping water and nitrogen together before flowering. Many growers also report that Immunity Mango Special and Immunity Gold sprays helped their whole orchard flower together, but these are individual experiences, not a guarantee."),
       ("What if some trees are in flower and others have already set fruit?", "Treat them as separate blocks. Protect the flowering block from hoppers and mildew without spraying at full bloom, and give the fruit-set block light, regular irrigation. Do not water the whole orchard on one schedule."),
       ("Does uneven flowering reduce the crop?", "It can. Sprays and irrigation timed for one stage can harm another, and harvest becomes harder because fruit matures at different times. How much you lose depends on the orchard and the season."),
       ("When should I ask an expert about uneven flowering?", "If more than a few trees are behind, if shoots are still pushing leaves in December, or if trees are in flower and fruit set together, send a photo of the trees to our team on WhatsApp and also ask your KVK or state horticulture department."),
       ('Does temperature affect when mango flowers?', 'Yes. Cool nights promote flowering and high day temperatures can hold it back, so a warm winter can delay flowering and leave an orchard staggered. Blocks that differ in shade, slope or shelter can also flower at different times.'),
       ('Does holding back water help mango flower evenly?', 'A dry spell before flowering helps, which is why NHB advises avoiding frequent irrigation for 2 to 3 months before the flowering season. It only helps evenness if the whole block is stopped together and wet corners and leaks are fixed. On very sandy soil or weak trees, ask your KVK.')],
  updated="2026-12-10",
  extra_src=[NHB("man004", "NHB: Mango harvesting and flushes"), NHB("man006", "NHB: Mango irrigation"), TNAU,
  ('ICAR-CISH: Water relation traits in mango (Indian Journal of Horticulture)', 'https://indianjournals.com/article/ijh-74-4-001'),
  ('ICAR: Post-harvest pruning and uniform flowering in Dashehari mango', 'https://epubs.icar.org.in/index.php/IJAgS/article/download/79137/33199/353261'),
  ('CSIRO: The role of temperature in mango flowering', 'https://www.csiro.au/en/news/all/articles/2020/april/climate-change-nt-mangoes'),
  ('Weather parameters and phenology of mango cultivars in South Gujarat', 'https://indianjournals.com/api/article-view/jkv-11-suppl-002'),
  ('Bally et al.: Effect of water stress on flowering and yield of Kensington Pride mango', 'https://ishs.org/ishs-article/509_30/')])

# ------------------------------------------------------------------ fruit drop
E(slug="fruit-drop", gu="fruit-drop", img="raw-mango.webp", alt="Raw mangoes picked from the tree",
  title="Mango Fruit Drop: When It Is Natural and When to Worry | Mango Farming",
  h1="Mango fruit drop: natural drop and drop you can prevent",
  desc="Why mangoes drop: too many flowers for the fruit a tree can carry, water stress, hot winds, hoppers, powdery mildew. What to do from February to May.",
  answer="A panicle carries hundreds of flowers and only a few become ripe mangoes, so heavy drop of tiny fruitlets is normal. Worry when marble-sized or larger fruit drop in numbers. Common causes are water stress, hot wind, sudden heavy irrigation after a dry spell, and pests or disease on the panicle. NHB reports that the May drop has the biggest effect on the final crop.",
  body="""
<h2>Three phases of drop</h2>
<table><thead><tr><th>When</th><th>Fruit size</th><th>What it means</th></tr></thead><tbody>
<tr><td>2-3 weeks after fruit set</td><td>Mustard to pea size</td><td>Mostly natural. The tree sheds the extra fruit it cannot carry.</td></tr>
<tr><td>March</td><td>Marble size</td><td>Gets worse with irregular water, hoppers or mildew.</td></tr>
<tr><td>April-May</td><td>Large fruit</td><td>Hot wind, water stress, fruit fly. Drop at this stage cuts the crop directly.</td></tr>
</tbody></table>

<h2>Which varieties drop more?</h2>
<p>According to NHB, drop is continuous and falls into three phases: pinhead drop, post-setting drop and the May drop. Of these the May drop has the greatest effect on final yield and deserves the most attention. NHB also says Langra is the most susceptible variety and Dashehari the least. That source does not cover Kesar or other varieties, so note in your own orchard when and where drop is heaviest.</p>

<h2>There is rarely a single cause</h2>
<p>NHB lists embryo abortion, weather, disturbed water relations, nutritional deficiency, pests and diseases, and hormonal imbalance. Do not assume one cause. Record when and where drop is heavy, then check water, wind, pests and nutrition one at a time.</p>

<h2>What helps fruit stay on the tree</h2>
<ul>
<li><b>Keep water steady.</b> NHB recommends 2-3 irrigations after fruit set in full-bearing trees, which it links to better set, less drop and better fruit size. A long dry spell followed by one heavy irrigation can itself cause drop. See <a href="/en/guides/mango-irrigation/">mango irrigation</a>.</li>
<li><b>Mulch the basin.</b> Dry grass or leaves conserve moisture and cool the roots.</li>
<li><b>Protect the panicle.</b> If hoppers and powdery mildew are not controlled at flowering, fruit does not hold. See <a href="/en/guides/hopper-powdery-mildew/">hopper and powdery mildew</a>.</li>
<li><b>Protect pollination.</b> Avoid insecticide on fully open flowers.</li>
<li><b>Sanitation.</b> Collect fallen fruit daily and remove it from the orchard, since fruit fly breeds in it (TNAU).</li>
<li><b>Hot wind.</b> Windbreak trees around the orchard help over the long term.</li>
</ul>

<h2>Nutrition and soil</h2>
<p>Trees with weak roots and tired soil hold fruit less well. Soil rich in organic matter and beneficial microbes lets roots take up water and nutrients better. A soil test and a matched fertilizer plan are the sound starting point. See <a href="/en/mango-fertilizer/">mango fertilizer schedule</a>.</p>

<h2>Fruitlets in clusters that stall ("jhumka")</h2>
<p>NHB describes fruitlets that set in clusters at the panicle tip, stop growing at pea or marble size and fall about a month after setting. It lists these causes: too few pollinators, old and overcrowded trees, indiscriminate spraying (including synthetic pyrethroids), a single-variety plantation, and bad weather during flowering. NHB's non-chemical measures:</p>
<ul>
<li>Place bee boxes in the orchard during flowering.</li>
<li>Do not spray insecticide at full bloom, to protect pollinators.</li>
<li>Control pests and diseases in time.</li>
<li>In new plantings, include 5-6% trees of another variety alongside the main one.</li>
</ul>
<p>NHB and other bulletins also mention growth-regulator sprays for fruit drop. These need exact dose and timing, so do not mix them yourself. Check with your agricultural university or KVK first.</p>
""",
  faq=[("Is it normal for mangoes to drop?", "Yes. Heavy drop of tiny fruitlets soon after set is natural. If larger fruit drop in numbers, look for the cause."),
       ("When should I irrigate after fruit set?", "NHB advises 2-3 irrigations after fruit set in bearing trees. Space them by soil type and weather, and avoid long dry gaps followed by heavy watering."),
       ("Which month's drop hurts most?", "According to NHB, the drop in May has the greatest effect on the final crop."),
       ("Which varieties drop more?", "NHB says Langra drops most and Dashehari least. It has no figures for Kesar."),
       ("Can I spray when the tree is in full bloom?", "Avoid insecticide on fully open flowers. Bees and flies are the pollinators, and spraying can reduce fruit set.")],
  updated="2026-12-01",
  extra_src=[NHB("man003", "NHB: Physiological disorders of mango (fruit drop, jhumka)"), NHB("man006", "NHB: Mango irrigation"), TNAU])

# ------------------------------------------------------------------ hopper & powdery mildew
E(slug="hopper-powdery-mildew", gu="hopper-powdery-mildew", img="flowering-2.webp", alt="Close-up of a mango panicle",
  title="Mango Hopper and Powdery Mildew: Spot Them Early | Mango Farming",
  h1="Hopper and powdery mildew on mango panicles: how to spot them and protect the crop",
  desc="The two biggest threats to mango flowers: mango hopper and powdery mildew. How to identify each, when they build up, and what to check before spraying.",
  answer="Hoppers suck sap from panicles and tender leaves and leave sticky honeydew on which black sooty mould grows. Powdery mildew puts a white powder on panicles and tiny fruit, and flowers fall. Both build up in cool, humid, cloudy weather, so daily scouting from the day panicles emerge is the strongest protection.",
  body="""
<h2>How to tell them apart</h2>
<table><thead><tr><th></th><th>Mango hopper</th><th>Powdery mildew</th></tr></thead><tbody>
<tr><td>What you see</td><td>Small wedge-shaped insects that jump when you shake the branch; sticky leaves and panicles, later black sooty mould</td><td>White floury powder on the panicle stalk, flowers and tiny fruit</td></tr>
<tr><td>When it builds up</td><td>From panicle emergence; worse in dense, shaded trees. NHB says populations peak in February-April and June-August</td><td>Cool nights, mist and cloud during flowering</td></tr>
<tr><td>Damage</td><td>Panicles dry, flowers and small fruit drop</td><td>Flowers dry and fall; fruit does not set</td></tr>
</tbody></table>
<p>NHB calls hoppers the most serious and widespread mango pest in the country. Sooty mould is a secondary problem: it grows on honeydew, so controlling the insects that make it is the real fix.</p>

<h2>Order of protection</h2>
<ol>
<li><b>One round every day from December.</b> Pick a few trees on each side of the orchard and check the same ones daily. Shake panicles and count hoppers.</li>
<li><b>Keep the canopy open.</b> Pruning after harvest lets air and light in and reduces both problems.</li>
<li><b>Spray at the right stage, only if needed.</b> NHB and TNAU describe hopper sprays at early panicle emergence, then again before full bloom and at pea-size fruit (NHB), or at panicle emergence and two weeks later (TNAU). For powdery mildew the long-standing recommendation is a sulphur-based fungicide. Use only products registered for mango, at label dose and per your KVK. Several chemicals named in older bulletins have since been banned or restricted in India, so do not rely on an old printed list.</li>
<li><b>Avoid insecticide on fully open flowers.</b> Pollinators set the fruit.</li>
<li><b>Rotate products.</b> Repeating one product lets pests become resistant.</li>
<li><b>Use natural enemies where you can.</b> NHB names a lacewing predator (<i>Mallada boninensis</i>), an egg parasite (<i>Polynema</i>) and the fungus <i>Beauveria bassiana</i> as natural controls for hoppers.</li>
</ol>

<h2>Three questions before spraying</h2>
<ul><li>Are the pest or disease actually visible, or is it fear?</li><li>What is the panicle stage: emerging, half open or full bloom?</li><li>Is rain or heavy dew forecast in the next 2 days?</li></ul>
<p>If in doubt, send a close-up photo on WhatsApp.</p>
""",
  faq=[("How do I recognise hoppers?", "Shake a flowering branch. Small jumping insects and sticky leaves mean hoppers."),
       ("When does powdery mildew build up?", "In cool nights, mist and cloudy days during flowering."),
       ("Can I spray open flowers?", "Avoid insecticide on fully open flowers because bees and flies pollinate then. If you must, ask your local expert."),
       ("Why is there black mould on the leaves?", "Sooty mould grows on the honeydew that hoppers (and mealybugs and scale insects) leave behind. Controlling those insects removes the cause."),
       ("Which products should I use?", "Only products registered for mango in India, at label dose, as advised by your KVK. This page does not give doses on purpose.")],
  updated="2026-12-01",
  extra_src=[NHB("man008", "NHB: Mango pests"), NHB("man002", "NHB: Mango diseases"), TNAU])

# ------------------------------------------------------------------ alternate bearing
E(slug="alternate-bearing", gu="alternate-bearing", img="harvest.webp", alt="A heap of harvested Kesar mangoes",
  title="Mango Alternate Bearing: Causes and How to Fix It | Mango Farming",
  h1="Why a mango tree bears heavily one year and little the next",
  desc="Causes of alternate (biennial) bearing in mango, which varieties are prone, and how post-harvest pruning, feeding and shoot care steady the crop.",
  answer="After a heavy crop the tree's stored food runs low, so the monsoon flush is late or thin. Flowers form on mature new shoots, so the next year gives little. Pruning straight after harvest, feeding, and protecting the monsoon flush help level the cycle over several years, not in one.",
  body="""
<h2>How the cycle runs</h2>
<ol>
<li>The tree carries a heavy crop in one year.</li>
<li>Harvest runs late, the tree is tired, and the monsoon flush is thin or late.</li>
<li>Late shoots do not mature before the cold, so flowering is poor.</li>
<li>In the light year the tree rests, grows plenty of shoots, and flowers heavily the next year.</li>
</ol>
<p>It is commoner in old, crowded orchards and in prone varieties. Weather also plays a part: unseasonal rain or a warm winter can spoil a year in any orchard.</p>

<h2>Which varieties are prone?</h2>
<p>NHB lists Dashehari, Langra and Chausa as biennial bearers, and Totapuri Red Small, Bangalora and Neelum as regular bearers. The <a href="https://en.vikaspedia.in/agriculture/crop-production/package-of-practices/fruits-1/mango-1/alternate-bearing-in-mango-and-its-management" rel="noopener" target="_blank">Vikaspedia</a> portal names Amrapali, Banganapalli, Bangalora and Neelum as comparatively regular. These sources have no specific information for Kesar, Hafus or other local varieties. If you record each tree's yield for 4-5 years you will learn how your own trees behave.</p>

<h2>The 60 days after harvest</h2>
<ul>
<li><b>Prune early.</b> Straight after harvest, remove dry, diseased, crossing and crowded inner branches, and old panicle stalks.</li>
<li><b>Feed.</b> Apply organic manure and fertilizer by soil test at the start of the monsoon. You are returning what the tree used. See the <a href="/en/mango-fertilizer/">fertilizer schedule</a>.</li>
<li><b>Protect the flush.</b> In August-September guard new shoots from pests. These shoots carry next year's flowers.</li>
<li><b>Look after the soil.</b> Hard, tired soil keeps roots shallow. Organic matter and soil microbes help the tree sustain cropping.</li>
</ul>

<h2>What research shows</h2>
<p>At ICAR-CISH Lucknow, a 2011-2015 <a href="https://epubs.icar.org.in/index.php/IJAgS/article/download/79137/33199/353261" rel="noopener" target="_blank">trial</a> used 10-12 year old Dashehari trees (7.5 x 7.5 m). Right after harvest whole-tree branches were cut back below the first node, and paclobutrazol was applied to the soil in September. Treated trees out-yielded unpruned trees in all four years: 15.64 kg per tree against 7.98 kg in year 1, and 53.76 kg against 37.91 kg in year 4.</p>
<p>Two cautions. First, the gain came from pruning and paclobutrazol together, not pruning alone. Second, pruning in October reduced flowering and increased new leaves, so prune right after harvest, not late. The flowering benefit had also narrowed by year 4, so do not expect a miracle in one season.</p>

<h2>About Cultar (paclobutrazol)</h2>
<p>Many growers use it to break the cycle. It can work, but running it year after year at rising doses without caring for soil and tree health is risky. See <a href="/en/guides/cultar/">Cultar: an honest guide</a>.</p>

<h2>Cultar: three institutions, three different figures</h2>
<table><thead><tr><th>Source</th><th>What it says</th></tr></thead><tbody>
<tr><td><a href="https://www.nhb.gov.in/pdf/fruits/mango/man003.pdf" rel="noopener" target="_blank">National Horticulture Board</a></td><td>4 g per tree, soil application in September, every year, especially for young trees</td></tr>
<tr><td><a href="https://cish.icar.gov.in/irregularMango.php" rel="noopener" target="_blank">ICAR-CISH</a></td><td>3.2 ml per metre of canopy diameter, drenched into soil in September. Full dose in year 1 and half in year 2 on Dashehari. CISH reports about 25% more yield in the on year and about 60% of a normal crop in the off year</td></tr>
<tr><td><a href="https://en.vikaspedia.in/agriculture/crop-production/package-of-practices/fruits-1/mango-1/alternate-bearing-in-mango-and-its-management" rel="noopener" target="_blank">Vikaspedia</a></td><td>5 g per tree in September-October, applied to soil and irrigated immediately</td></tr>
</tbody></table>
<p>Units and product strengths differ, so do not copy any one figure. Set the dose from the product label and your agricultural university or KVK. The Lucknow researchers warn that paclobutrazol residues are a concern and recommend applying it in the on year, after post-harvest pruning. If you export, check residue limits first.</p>

<h2>Other measures</h2>
<p>NHB mentions two more: removing part of the flowers in the on year to lower crop load, and ringing branches (removing a strip of bark) on healthy, vigorous trees in August or early September, never on weak trees. Talk to your KVK before trying either.</p>
""",
  faq=[("Does every mango tree bear in alternate years?", "No. It depends on variety, management, tree age and weather. Orchards with good post-harvest care are steadier."),
       ("When should I prune after harvest?", "Right after harvest ends, before the monsoon flush starts."),
       ("My tree has not fruited for two years. What should I do?", "Check roots, trunk and soil first. Send photos of the tree and soil on WhatsApp and our team will tell you what to look at."),
       ("Can the cycle be fixed in a year?", "No. In the Lucknow trial it took four years, and ICAR-CISH advises a full dose in year 1 and half in year 2 for paclobutrazol on Dashehari."),
       ("Can I prune at any time?", "No. In the trial, October pruning reduced flowering. Prune straight after harvest."),
       ("Which varieties are regular bearers?", "NHB: Totapuri Red Small, Bangalora, Neelum. Vikaspedia: Amrapali, Banganapalli, Bangalora, Neelum. These sources do not cover Kesar.")],
  updated="2026-12-01",
  extra_src=[("ICAR-CISH: Irregular bearing in mango", "https://cish.icar.gov.in/irregularMango.php"), ("Barman and Mishra, Indian Journal of Agricultural Sciences, 2018", "https://epubs.icar.org.in/index.php/IJAgS/article/download/79137/33199/353261"), NHB("man003", "NHB: Physiological disorders of mango"), ("Vikaspedia: Alternate bearing in mango", "https://en.vikaspedia.in/agriculture/crop-production/package-of-practices/fruits-1/mango-1/alternate-bearing-in-mango-and-its-management")])

# ------------------------------------------------------------------ drying trees
E(slug="drying-trees", gu="drying-trees", img="old-orchard.webp", alt="A farmer in an old mango orchard",
  title="Mango Tree Drying Up? Dieback, Trunk Borer, Roots | Mango Farming",
  h1="A mango tree drying from the top or one side: how to find the cause",
  desc="Common causes of drying mango trees: dieback, trunk borer, termites, waterlogging, saline or hard soil. Identify by symptom and know what to do first.",
  answer="First see where the drying starts: the tip of a branch, the trunk, or the whole tree at once. Drying from the tip often means a fungus, holes and sawdust in the trunk mean a borer, and a pale tree overall points to roots or soil.",
  body="""
<h2>From symptom to cause</h2>
<table><thead><tr><th>What you see</th><th>Likely cause</th><th>First step</th></tr></thead><tbody>
<tr><td>Branches dry from the tip downward, sometimes gum oozes</td><td>Dieback (fungal)</td><td>Cut back to healthy wood, apply a recommended wound paste, burn the cuttings</td></tr>
<tr><td>Holes in the trunk or thick branch with wood dust below</td><td>Stem borer or bark-eating caterpillar</td><td>Clean the hole and treat as advised; show it to an expert</td></tr>
<tr><td>Mud tubes on the trunk, bark eaten</td><td>Termites</td><td>Clear debris near the trunk and treat as advised</td></tr>
<tr><td>Whole tree pale after monsoon, leaves yellow</td><td>Waterlogging, root rot</td><td>Drain water, raise the basin</td></tr>
<tr><td>Leaf edges scorched, white crust on soil</td><td>Saline water or soil</td><td>Test water and soil</td></tr>
</tbody></table>

<h2>What NHB says about the two borers</h2>
<p>For the stem borer (<i>Batocera rufomaculata</i>), NHB says grubs bore upward inside the stem and the beetles emerge in July-August. The cultural measure is to clean the tunnel with a stiff wire and seal the entrance with mud or cotton wool. TNAU adds that tunnel treatments should not be done during the bearing stage. For the bark-eating caterpillar, larvae feed from April to December and old, shaded, neglected orchards are the most vulnerable. Remove the webs from the trunk and reduce shade by pruning.</p>

<h2>What not to do</h2>
<ul><li>Do not try one chemical after another without knowing the cause.</li><li>Do not leave dry branches in the orchard. Disease spreads from them.</li><li>Do not give a drying tree a heavy dose of fertilizer or water all at once.</li></ul>

<h2>Quick help</h2>
<p>Send four photos on WhatsApp: the whole tree, a close-up of the drying branch, the base of the trunk, and the soil around the trunk. Our team will say what to check.</p>
""",
  faq=[("Why do mango branches dry from the top?", "Usually fungal dieback. Cut back to healthy wood, protect the cut with a recommended paste and destroy the cuttings."),
       ("What do holes and sawdust in the trunk mean?", "A trunk or bark borer. Untreated, an entire branch or tree can be lost."),
       ("Can an old, shaded orchard have more borer attack?", "Yes. NHB notes that bark-eating caterpillar is worst in old, shaded, neglected orchards, so pruning and cleaning help."),
       ("Should I treat the trunk while the tree is fruiting?", "TNAU advises against tunnel treatments for stem borer during the bearing stage. Ask your KVK about timing.")],
  updated="2026-12-01",
  extra_src=[NHB("man008", "NHB: Mango pests"), TNAU])

# ------------------------------------------------------------------ cultar
E(slug="cultar", gu="cultar", img="fruit-on-tree.webp", alt="Raw mangoes hanging on the tree",
  title="Cultar (Paclobutrazol) in Mango: Benefits, Risks, Honest Advice | Mango Farming",
  h1="Using Cultar (paclobutrazol) on mango? What to know",
  desc="What Cultar (paclobutrazol) does in mango, when it is used, the risk of rising doses year after year, and why roots and soil need care alongside it.",
  answer="Cultar (paclobutrazol) slows excess vegetative growth and helps mango flower. Research institutions recommend it with a defined dose and timing. Trouble starts when the dose creeps up every year and soil and roots are neglected: shoots get short, flowers come in tight bunches and the tree slowly weakens.",
  body="""
<h2>What it does</h2>
<p>Paclobutrazol reduces the tree's production of gibberellin, a growth hormone. The tree makes fewer new shoots and turns towards flowering. That is why it is popular in orchards with alternate bearing.</p>

<h2>Where the trouble starts</h2>
<ul>
<li><b>Rising dose every year:</b> "a bit more than last year" holds the tree down harder and harder.</li>
<li><b>It lingers in soil:</b> Research notes that paclobutrazol can persist in soil for a long time, so repeated use can build up.</li>
<li><b>Signs:</b> very short shoots, small crowded leaves, tight bunched flowers, weak new growth.</li>
<li><b>No food in it:</b> Cultar does not feed the tree. Pushing for heavy crops without feeding and root care tires the tree out.</li>
</ul>

<h2>If you use it</h2>
<ul>
<li>Set the dose from the product label and your agricultural university's advice, not from tree age or guesswork. Three institutions give three different figures; see the <a href="/en/guides/alternate-bearing/">comparison table</a>.</li>
<li>Decide each year whether it is needed, by looking at the tree.</li>
<li>Pair it with post-harvest pruning, organic manure and soil care. The Lucknow researchers recommend applying it in the on year, after post-harvest pruning.</li>
<li>If a tree is weak, drying, or has not fruited for two years, find the cause first. See <a href="/en/guides/drying-trees/">drying mango trees</a>.</li>
<li>If you export, check residue limits before using it.</li>
</ul>

<h2>Why our free check asks about Cultar</h2>
<p>In the Mango Farming free check we ask whether you use Cultar and for how many years. Orchards using it need more support for soil and roots, so your answer changes the plan.</p>
""",
  faq=[("What does Cultar do in mango?", "It slows vegetative growth and helps flowering."),
       ("Should it be applied every year?", "Decide by the condition of the tree and on expert advice. Increasing the dose every year can weaken the tree."),
       ("My tree has weakened after Cultar. What now?", "Focus on post-harvest pruning, organic manure and root and soil care. Send a photo of the tree on WhatsApp."),
       ("What dose should I use?", "The figures from NHB, ICAR-CISH and Vikaspedia all differ, so follow the label and your KVK. This page does not give a dose.")],
  updated="2026-12-01",
  extra_src=[("ICAR-CISH: Irregular bearing in mango", "https://cish.icar.gov.in/irregularMango.php"), NHB("man003", "NHB: Physiological disorders of mango")])

# ------------------------------------------------------------------ NEW: irrigation
E(slug="mango-irrigation", gu=None, img="orchard-wide.webp", alt="A wide view of a mango orchard",
  title="Mango Irrigation in India: Schedule by Age and Stage | Mango Farming",
  h1="Mango irrigation: how often to water young trees and bearing trees",
  desc="How often to irrigate young and bearing mango trees, why to avoid frequent irrigation before flowering, and how many irrigations after fruit set, from NHB and TNAU.",
  answer="Young mango trees need frequent watering in the dry season, and bearing trees need far less. NHB says full-bearing trees need no irrigation until fruit set, should avoid frequent irrigation 2-3 months before flowering, and get 2-3 irrigations after fruit set. Drip uses about one-third of the water of conventional irrigation (TNAU).",
  body="""
<h2>By age (dry season)</h2>
<table><thead><tr><th>Tree age</th><th>Interval (NHB)</th></tr></thead><tbody>
<tr><td>First year</td><td>Every 2-3 days, because roots are shallow</td></tr>
<tr><td>Years 2-5</td><td>Every 4-5 days</td></tr>
<tr><td>Years 5-8</td><td>10-15 days between irrigations</td></tr>
<tr><td>Full bearing</td><td>None needed before fruit set; then 2-3 irrigations after fruit set</td></tr>
</tbody></table>
<p>NHB also notes that the amount and frequency depend on soil type, climate (especially rainfall and its spread) and tree age. In the monsoon no irrigation is needed unless there is a long dry spell. Light sandy soil dries faster than heavy soil, so adjust the intervals in the table to your own soil.</p>

<h2>Around flowering and fruit set</h2>
<ul>
<li><b>Before flowering:</b> avoid frequent irrigation for 2-3 months before the flowering season (NHB). Watering at this time can push the tree to grow leaves instead of flowers. See <a href="/en/guides/flowering/">why mango flowers poorly</a>.</li>
<li><b>High-density orchards on drip:</b> TNAU says to withhold irrigation and fertigation for 30 days before flowering to induce stress, and restart when flowering begins.</li>
<li><b>After fruit set:</b> 2-3 irrigations. NHB links this to more fruit set, less fruit drop and better fruit size and quality. Keep them steady. See <a href="/en/guides/fruit-drop/">fruit drop</a>.</li>
</ul>

<h2>Method</h2>
<ul>
<li>Irrigate in basins around each tree to save water (NHB).</li>
<li>Irrigate intercrops separately, as each crop needs (NHB).</li>
<li>TNAU says micro-irrigation uses about one-third of the water of conventional systems, and that conventional systems irrigate weekly in the establishment period.</li>
</ul>

<h2>What these sources do not tell you</h2>
<p>NHB and TNAU do not give litres per tree per stage, nor Kesar-specific schedules. Treat the table as a starting framework and adjust by soil, rainfall and what your trees show. Your KVK or the state university can give local figures.</p>
""",
  faq=[("How often should I water a young mango tree?", "NHB: every 2-3 days in the first dry season, every 4-5 days in years 2-5. Use less in the monsoon."),
       ("Do bearing mango trees need irrigation?", "NHB says none is needed before fruit set in full-bearing trees, then 2-3 irrigations after fruit set."),
       ("When should I stop irrigating before flowering?", "NHB says avoid frequent irrigation for 2-3 months before the flowering season. TNAU withholds water and fertigation for 30 days before flowering in high-density drip orchards."),
       ("How much water does a mango tree need?", "These sources give intervals, not litres. Ask your KVK for figures for your soil and spacing."),
       ("Does drip save water?", "TNAU says micro-irrigation uses about one-third of the water of conventional irrigation.")],
  updated="2026-12-01",
  extra_src=[NHB("man006", "NHB: Mango irrigation"), TNAU])

# ------------------------------------------------------------------ NEW: harvest and maturity
E(slug="mango-harvest-maturity", gu=None, img="harvest.webp", alt="Harvested mangoes in a crate",
  title="Mango Harvest Maturity: When to Pick and How to Handle | Mango Farming",
  h1="When to harvest mangoes: maturity signs and careful handling",
  desc="Signs a mango is ready to pick (weeks after fruit set, pulp colour, shoulders), how to harvest and pack, and what NHB says about grading, storage and ripening.",
  answer="Mangoes are picked at the mature green stage, not ripe. NHB gives about 12 weeks after fruit set for Dashehari and Langra and about 15 weeks for Chausa and Mallika, and says the best field sign is cream to light-yellow pulp with a hardening stone. Pick with a 10-20 cm stalk and keep fruit in shade.",
  body="""
<h2>Signs of maturity</h2>
<table><thead><tr><th>Sign</th><th>What NHB says</th></tr></thead><tbody>
<tr><td>Weeks after fruit set</td><td>Dashehari and Langra about 12 weeks; Chausa and Mallika about 15 weeks</td></tr>
<tr><td>Pulp colour</td><td>The best indicator: pulp turns cream to light yellow and the stone hardens</td></tr>
<tr><td>Shape (Alphonso)</td><td>Shoulders outgrow the stalk attachment; skin light green with a yellowish-red blush</td></tr>
</tbody></table>
<p>These sources do not list weeks or numeric indices (such as TSS) for Kesar. Record fruit-set date and harvest date on a few trees each year to build your own figure, and cut one test fruit to look at the pulp. Weather and variety move the timing.</p>

<h2>Harvesting</h2>
<ul>
<li>Harvest at the mature green stage, by hand or with a harvester.</li>
<li>Leave a 10-20 cm stalk on the fruit so latex does not run down the skin and mark it in storage (NHB).</li>
<li>Keep field containers to 25 kg or less and keep fruit in shade (NHB).</li>
<li>TNAU says harvest on clear, dry days and avoid injuring the fruit.</li>
<li>NHB describes a low-cost harvester developed at CISH Lucknow, with a pouch, blade and nylon chute, that it says does about 800-1,000 fruits per hour per worker and cuts impact damage.</li>
</ul>
<p>Waiting periods matter too. If you have sprayed, respect the pre-harvest interval on the label. TNAU lists, for example, 12-14 days for some older insecticides.</p>

<h2>After harvest</h2>
<ul>
<li><b>Losses:</b> NHB puts post-harvest loss from harvest to consumption at 25-40%, much of it avoidable with proper harvesting, transport and storage.</li>
<li><b>Grading:</b> grade by size, weight, colour and maturity. Larger fruit take 2-4 days longer to ripen, so do not pack large and small together. Discard immature, overripe, damaged and diseased fruit.</li>
<li><b>Latex:</b> for export, NHB describes cutting the stalk about 1 cm from the fruit and inverting the fruit for 2 hours to drain latex.</li>
<li><b>Packing:</b> CFB boxes of 5 kg and 10 kg, cushioning and an LDPE liner are listed by NHB to reduce bruising and shrinkage.</li>
<li><b>Storage:</b> mature green fruit keeps about 4-10 days at room temperature depending on variety. NHB lists variety-specific cold-store temperatures for export fruit, such as 12 degrees C for Dashehari and 14 degrees C for Langra, and says fruit keeps 3-4 weeks in good condition at low temperature.</li>
<li><b>Hot water:</b> NHB reports hot-water treatment at 48 degrees C for one hour gave total control of fruit fly in Alphonso and Totapuri trials at IIHR Bangalore. TNAU describes a 52 degrees C, 5-minute dip before waxing. These are export-oriented practices.</li>
<li><b>Ripening:</b> local sales usually need no treatment. NHB mentions controlled ethephon dipping for unevenly ripening early fruit. Calcium carbide is banned for ripening in India.</li>
</ul>

<h2>Spongy tissue</h2>
<p>In Alphonso, a patch of pulp can fail to ripen. NHB links this to high temperature and sun exposure after harvest, and suggests mulching and exposing fruit to 10-15 degrees C for 10-18 hours after harvest. See <a href="/en/guides/mango-disorders/">mango disorders</a>.</p>
""",
  faq=[("How do I know a mango is ready to harvest?", "NHB gives about 12 weeks after fruit set for Dashehari and Langra, 15 for Chausa and Mallika, and cream to light-yellow pulp with a hard stone as the best field sign. Kesar is not covered, so check by cutting a test fruit."),
       ("Why leave a stalk on the fruit?", "A 10-20 cm stalk stops latex running down the skin and marking the fruit in storage."),
       ("How much fruit is lost after harvest?", "NHB estimates 25-40% from harvest to consumption, reducible with careful handling."),
       ("Is carbide safe for ripening?", "No. Calcium carbide is banned for ripening in India. Let fruit ripen naturally, or use approved controlled methods.")],
  updated="2026-12-01",
  extra_src=[NHB("man004", "NHB: Mango harvesting"), NHB("man009", "NHB: Mango post-harvest technology"), TNAU, ("ICAR-CISH: Post-harvest and cool chain protocol for mango", "https://cish.icar.gov.in/protocol_export.php")])

# ------------------------------------------------------------------ NEW: pests & diseases
E(slug="mango-pests-diseases", gu=None, img="flowering-2.webp", alt="Mango panicle inspected for pests",
  title="Mango Pests and Diseases in India: Identify and Manage | Mango Farming",
  h1="Mango pests and diseases: what to look for, when, and non-chemical control first",
  desc="Hopper, mealybug, fruit fly, midge, borers, shoot gall psylla, leaf webber, stone weevil, anthracnose, powdery mildew: symptoms, timing and cultural control from NHB and TNAU.",
  answer="Insects that attack during flowering and fruiting do the most damage, and hoppers are the most widespread. Most pests are tied to a season, so a calendar plus scouting beats calendar spraying. Cultural measures such as ploughing, pruning, sanitation, bands and traps come first. Chemical choice must follow current registration and your KVK.",
  body="""
<p class="small">NHB and TNAU bulletins list some insecticides that have since been banned or restricted in India. This page therefore gives symptoms, timing and cultural control only. Use only products registered for mango, at label dose, as advised by your KVK.</p>

<h2>Pests by season</h2>
<table><thead><tr><th>Pest</th><th>What it does</th><th>When</th><th>Cultural control</th></tr></thead><tbody>
<tr><td>Hopper</td><td>Sucks sap from panicles and tender parts; honeydew then sooty mould</td><td>Peaks Feb-Apr and Jun-Aug (NHB)</td><td>Open canopy; natural enemies; see <a href="/en/guides/hopper-powdery-mildew/">hopper and powdery mildew</a></td></tr>
<tr><td>Mealybug</td><td>Sap feeding, wilting, honeydew</td><td>Females go down trunks in Apr-May to lay eggs in soil; nymphs climb and attack at flowering</td><td>Flood orchard in October, plough in November, 400-gauge 25 cm polythene band on trunks in Nov-Dec (NHB); TNAU adds a 20 cm band and the predator <i>Cryptolaemus</i></td></tr>
<tr><td>Inflorescence midge</td><td>Larvae tunnel the flower axis; young fruit turns yellow and drops</td><td>At bud burst</td><td>Plough orchard to expose pupae to sun</td></tr>
<tr><td>Fruit fly</td><td>Larvae feed on pulp; fruit looks normal outside then drops</td><td>Emerges April, peaks May-July (NHB)</td><td>Collect and destroy fallen fruit, plough interspaces, methyl eugenol traps (TNAU: about 25 per hectare)</td></tr>
<tr><td>Scale insects</td><td>Sap loss, honeydew</td><td>Not given</td><td>Prune and destroy heavily infested parts</td></tr>
<tr><td>Shoot borer</td><td>Bores young shoots and panicle stalks</td><td>From the start of a new flush</td><td>Clip and destroy attacked shoots</td></tr>
<tr><td>Bark-eating caterpillar</td><td>Feeds on bark under silk webs</td><td>April-December</td><td>Remove webs, reduce shade</td></tr>
<tr><td>Stem borer</td><td>Grubs bore up the stem; branches dry</td><td>Beetles emerge July-August</td><td>Clean tunnel with wire; seal with mud or cotton wool</td></tr>
<tr><td>Shoot gall psylla</td><td>Hard green conical galls; no fruit set</td><td>Nymphs Aug-Sept; galls Sept-Oct</td><td>Collect and destroy galls containing nymphs</td></tr>
<tr><td>Leaf webber</td><td>Webs shoots and leaves together</td><td>April-December</td><td>Prune and burn infested shoots Apr-Jul; rake soil around trees in January</td></tr>
<tr><td>Stone weevil</td><td>Grub feeds on stone and discolours pulp</td><td>Eggs laid in ripening fruit</td><td>Destroy affected fruit; dig soil to expose hibernating weevils. High-sugar varieties are more susceptible</td></tr>
</tbody></table>
<p>A 2021 ICAR review (Indian Horticulture) lists the hopper, mealybug, inflorescence midge, fruit fly, scale insect, shoot borer, leaf webber and stone weevil among the major mango pests, and notes that insects attacking during flowering and fruiting cause the most severe damage.</p>

<h2>Diseases</h2>
<ul>
<li><b>Powdery mildew:</b> spreads in flowering when rain or mist comes with cooler nights (NHB). TNAU lists sulphur as the established option.</li>
<li><b>Anthracnose and stalk-end rot:</b> favoured by high humidity, frequent rain and temperatures of about 24-32 degrees C (NHB). TNAU describes pre-harvest sprays at 15-day intervals. Careful handling at harvest reduces later rot.</li>
<li><b>Sooty mould:</b> secondary, grows on honeydew. Control the hoppers, mealybugs and scales and it goes away. TNAU advises against spraying in cloudy weather.</li>
<li><b>Malformation:</b> see <a href="/en/guides/mango-disorders/">mango disorders</a>. TNAU recommends disease-free planting material, removal of diseased plants, and pruning 15-20 cm below symptoms.</li>
<li><b>Dieback and trunk problems:</b> see <a href="/en/guides/drying-trees/">drying mango trees</a>.</li>
</ul>

<h2>Principles that keep working</h2>
<ul>
<li>Scout before you spray. Know the pest, the stage and the weather.</li>
<li>Keep canopies open and orchards clean. Old, shaded, neglected orchards suffer most.</li>
<li>Protect pollinators at bloom.</li>
<li>Rotate products and observe the pre-harvest interval on the label.</li>
<li>Export fruit needs registered products and residue-limit checks.</li>
</ul>
""",
  faq=[("Which mango pest is the most serious?", "NHB calls the hopper the most serious and widespread mango pest in the country."),
       ("When is fruit fly a problem?", "NHB says it emerges in April and peaks in May-July, when fruit matures. Collect fallen fruit and use traps."),
       ("How do I stop mealybugs climbing the tree?", "NHB suggests polythene bands (400 gauge, 25 cm wide) on the trunk in November-December, plus flooding in October and ploughing in November to expose eggs."),
       ("Which pesticide should I use?", "This page does not name doses or products on purpose. Use only products registered for mango in India, at label dose, as advised by your KVK."),
       ("Why are older bulletins risky?", "Several chemicals in them have since been banned or restricted. Check current registration before using any product listed in an old bulletin.")],
  updated="2026-12-01",
  extra_src=[NHB("man008", "NHB: Mango pests"), NHB("man002", "NHB: Mango diseases"), TNAU, ("Singh and Baradevanal, Indian Horticulture, 2021: Mango insect pests and IPM", "https://epubs.icar.org.in/index.php/IndHort/article/download/117199/45400/473168"), ("NIPHM: IPM package for mango", "https://niphm.gov.in/IPMPackages/Mango.pdf")])

# ------------------------------------------------------------------ NEW: disorders
E(slug="mango-disorders", gu=None, img="fruit-on-tree.webp", alt="Young mango fruits on a branch",
  title="Mango Disorders: Malformation, Black Tip, Spongy Tissue, Jhumka | Mango Farming",
  h1="Mango disorders that are not pests: malformation, black tip, spongy tissue and jhumka",
  desc="Symptoms and non-chemical measures for mango malformation, black tip (brick kiln fumes), spongy tissue, clustering of fruitlets (jhumka), alternate bearing and fruit drop, from NHB.",
  answer="Several mango problems are not caused by a visible insect: malformed panicles, black tip at the fruit end, spongy pulp and stalled fruit clusters. NHB describes the symptoms and non-chemical measures for each. Match what you see to the table before spending on sprays.",
  body="""
<h2>At a glance</h2>
<table><thead><tr><th>Disorder</th><th>What you see</th><th>Cause (NHB)</th><th>Non-chemical measures</th></tr></thead><tbody>
<tr><td>Malformation</td><td>Thick, short, compact panicle with stunted greenish male flowers; bracts and sepals larger than normal; the panicle stays on the tree a long time</td><td>Not firmly established; linked to cultural and nutritional factors, mites, fungal and viral agents, hormonal imbalance</td><td>Remove malformed panicles at bud burst; TNAU adds disease-free planting material and pruning 15-20 cm below symptoms</td></tr>
<tr><td>Black tip</td><td>Yellowing at the fruit's distal end from marble stage, turning brown then black; growth stops; fruit unmarketable. Serious in Dashehari</td><td>Fumes from brick kilns (carbon monoxide, sulphur dioxide, ethylene); irrigation and tree condition affect severity</td><td>Plant orchards North-South; site 5-6 km from brick kilns</td></tr>
<tr><td>Spongy tissue</td><td>Alphonso: a pulp patch fails to ripen</td><td>Ripening enzymes inactive with high temperature and post-harvest sun exposure</td><td>Mulching; expose fruit to 10-15 degrees C for 10-18 hours after harvest</td></tr>
<tr><td>Jhumka (clustering)</td><td>Fruitlets in clusters at panicle tips, stall at pea or marble size, drop about a month after set</td><td>Too few pollinators, old crowded trees, indiscriminate spraying, single-variety plantation, bad weather at bloom</td><td>Bee boxes at flowering; no insecticide at full bloom; 5-6% other varieties in new plantings</td></tr>
<tr><td>Alternate bearing</td><td>Heavy crop then little or none</td><td>Genetic, physiological, environmental and nutritional</td><td>See <a href="/en/guides/alternate-bearing/">alternate bearing</a></td></tr>
<tr><td>Fruit drop</td><td>Continuous drop in three phases</td><td>Embryo abortion, climate, water, nutrition, pests, hormones</td><td>See <a href="/en/guides/fruit-drop/">fruit drop</a></td></tr>
</tbody></table>

<h2>Notes on each</h2>
<h3>Malformation</h3>
<p>Because the cause is not firmly established, there is no single cure. Cut out and destroy malformed panicles instead of leaving them on the tree. NHB also lists growth-regulator and fungicide options. Their rates are not repeated here; confirm with your KVK.</p>
<h3>Black tip</h3>
<p>If kiln smoke blows over your orchard, black tip can be severe regardless of what you spray. NHB lists a borax spray series starting at pea stage as a chemical option. Confirm rate and timing with your KVK.</p>
<h3>Spongy tissue</h3>
<p>This is a post-harvest ripening problem, not a disease. Keep harvested fruit out of the sun. See <a href="/en/guides/mango-harvest-maturity/">harvest and maturity</a>.</p>

<h2>Check before you spray</h2>
<p>These sources do not mention Kesar. If you see one of these symptoms, photograph it and send it on WhatsApp, and ask your KVK, before buying inputs.</p>
""",
  faq=[("What causes black tip in mango?", "NHB attributes it to fumes from brick kilns. It starts as yellowing at the fruit's distal end from marble stage and turns brown, then black."),
       ("What is spongy tissue?", "A patch of pulp that fails to ripen, seen in Alphonso. NHB links it to high temperature and sun exposure after harvest."),
       ("What causes jhumka?", "NHB lists too few pollinators, old crowded trees, indiscriminate spraying, single-variety plantations and bad weather during flowering."),
       ("Is malformation curable?", "NHB says the cause is not firmly established. Remove and destroy malformed panicles and use clean planting material, and ask your KVK about further options.")],
  updated="2026-12-01",
  extra_src=[NHB("man003", "NHB: Physiological disorders of mango"), TNAU])

EN_ORDER = ["flowering", "uneven-flowering", "fruit-drop", "hopper-powdery-mildew", "alternate-bearing", "mango-irrigation", "mango-harvest-maturity", "mango-pests-diseases", "mango-disorders", "drying-trees", "cultar"]
EN_PROBLEM = {"flowering": "flowering", "uneven-flowering": "flowering", "fruit-drop": "drop", "alternate-bearing": "alternate", "hopper-powdery-mildew": "pest", "mango-pests-diseases": "pest", "drying-trees": "dying"}
