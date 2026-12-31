# -*- coding: utf-8 -*-
"""Site content. Prices and package text come from Mehr's live Fiverr gigs (checked 2 Dec 2026).
Reviews are copied word for word from his public Fiverr reviews."""

YE = "Year-end offer price on Fiverr"

GIGS = {
 "youtube-ads": dict(name="YouTube video promotion", slug="do-top-youtube-channel-promotion",
   one="Google Ads that show your video to viewers in your niche, worldwide. Ad spend included.",
   long="Send your link and I run Google Ads campaigns that put your video in front of people interested in your niche: music, vlogs, gaming, podcasts, tutorials or business content. Ad spend is included in the price. Views, subscribers and engagement depend on your video, so fixed numbers aren’t guaranteed.",
   price_note=YE, pk=[("Basic", 10, "Promote 1 video to 1,000 niche-related viewers worldwide"),
                      ("Standard", 30, "Promote 1 video to 2,000 niche-related viewers worldwide"),
                      ("Premium", 90, "Promote 1 video to 6,000 niche-related viewers worldwide")]),
 "music": dict(name="Music video promotion", slug="do-mega-youtube-video-promotion-to-music-lovers",
   one="Ads aimed at music fans, for artists, labels and new releases.",
   long="For artists and labels. I target audiences with music interests through Google Ads in-stream and in-feed placements, alongside social media posts. No fixed or guaranteed views, likes or subscribers.",
   price_note="Ad spend included", pk=[("Basic", 15, "Promote 1 video to 1,000 music lovers worldwide"),
                      ("Standard", 60, "Promote 1 video to 4,000 music lovers worldwide"),
                      ("Premium", 145, "Promote 1 video to 10,000 music lovers worldwide")]),
 "shorts": dict(name="YouTube Shorts promotion", slug="do-youtube-shorts-video-promotion",
   one="Google Ads for your Shorts, shown to viewers interested in your niche.",
   long="I review your Short and who it’s for, research matching interests, then set up, run and adjust a Google Ads campaign, with a summary at the end. Ad spend is included; you only send the link. No bots, click farms or view exchanges.",
   price_note=YE, pk=[("Basic", 10, "Promote 1 Short to 1,000 people worldwide"),
                      ("Standard", 45, "Promote 1 Short to 3,000 people worldwide"),
                      ("Premium", 85, "Promote 1 Short to 6,000 people worldwide")]),
 "podcast": dict(name="Podcast video promotion", slug="promote-your-youtube-podcast-videos-to-relevant-audiences",
   one="Ads for podcast episodes, targeted by topic and audience interest.",
   long="A targeted Google Ads campaign for one podcast episode, built around its topic, language, niche and audience interests, monitored and refined while it runs, with a final summary.",
   price_note=YE, pk=[("Starter", 10, "Promote 1 podcast video to a worldwide audience of 1,000+ people"),
                      ("Expanded", 45, "Promote 1 podcast video to a worldwide audience of 3,000+ people"),
                      ("Premium", 90, "Promote 1 podcast video to a worldwide audience of 6,000+ people")]),
 "multi": dict(name="Promote several videos at once", slug="promote-multiple-youtube-videos-with-google-ads",
   one="One order, a Google Ads campaign for each of 2, 3 or 5 videos.",
   long="Setup and management for each included video, with targeting by interests, topics, audience signals and placements, and a final performance summary. This is paid advertising, not organic promotion.",
   price_note="Ad spend included", pk=[("2 videos", 30, "2 videos, 1,000+ people per video, worldwide"),
                      ("3 videos", 45, "3 videos, 1,000+ people per video, worldwide"),
                      ("5 videos", 75, "5 videos, 1,000+ people per video, worldwide")]),
 "niche-targeted": dict(name="USA-targeted YouTube promotion", slug="do-targeted-countries-youtube-promotion",
   one="Ads shown only to viewers in the United States.",
   long="Your video advertised to viewers in the US, mainly through Google Ads in-stream and in-feed ads, plus niche-related playlists and social posts. US viewers cost more to reach than worldwide audiences. Drugs, gambling and explicit content aren’t accepted. No fixed or guaranteed numbers.",
   price_note="Ad spend included", pk=[("USA Tester", 125, "Promote 1 video to 1,000 viewers in the USA"),
                      ("USA Potential", 245, "Promote 1 video to 2,000 viewers in the USA"),
                      ("USA King Maker", 625, "Promote 1 video to 5,000 viewers in the USA")]),
 "organic": dict(name="Organic YouTube promotion", slug="promote-your-youtube-video-in-usa-and-canada",
   one="Discovery through niche-related playlists, suggested videos and web placements.",
   long="Promotion through niche-related playlists, suggested and related videos and website placements, aimed at more traffic and engagement over time. No fixed or guaranteed views or subscribers.",
   price_note="Prices on Fiverr", pk=[("Tester", 20, "Promotion to 1,000 people worldwide"),
                      ("Average", 55, "Promotion to 3,000 people worldwide"),
                      ("Diamond", 115, "Promotion to 6,000 people worldwide")]),
 "google-ads": dict(name="Google Ads setup for your YouTube videos", slug="set-up-google-ads-for-your-youtube-videos",
   one="Video campaigns built in your own Google Ads account. Ad spend paid by you.",
   long="I set up and manage a YouTube video campaign in your own Google Ads account: audience and keyword targeting, demographics, budget and bidding, and optimisation for cost per view. The price covers setup and management only; you choose and pay your ad budget directly to Google.",
   price_note="Ad spend not included", pk=[("Starter", 155, "1 video campaign, one target segment, no management"),
                      ("Viral", 295, "1 optimised campaign, 3 target segments, 7 days management"),
                      ("Sales maker", 495, "1 optimised campaign, up to 6 segments, 14 days management")]),
 "search-ads": dict(name="Google Search Ads (PPC)", slug="setup-google-search-ads-adwords-ppc-campaigns",
   one="Search campaigns with keyword research, ad copy and bid management.",
   long="A Google Search campaign built from scratch: keyword research, ad copy, audience targeting, negative keywords and placements, bids, devices and country targeting. Ad spend not included.",
   price_note="Ad spend not included", pk=[("Basic", 105, "Setup of 1 Google Search Ads campaign"),
                      ("Standard", 345, "Setup + 7 days management and optimisation"),
                      ("Premium", 995, "Setup + 30 days management and optimisation")]),
 "tracking": dict(name="Google Ads conversion tracking", slug="set-up-or-fix-google-ads-conversion-tracking-with-gtm",
   one="Set up or fix conversion tracking with Google Tag Manager and GA4.",
   long="Track the actions that matter, like form leads, purchases, calls, bookings and sign-ups, with Google Ads conversion actions, GTM tags and triggers, GA4 events and full testing for missing or duplicate firing.",
   price_note="Prices on Fiverr", pk=[("Essential", 55, "Set up or fix 1 conversion goal with GTM, tested"),
                      ("Business", 145, "Up to 3 conversion goals with GTM, GA4 and testing"),
                      ("Advanced", 245, "Up to 5 goals with GTM, GA4 and ecommerce tracking")]),
 "consulting": dict(name="Google Ads and YouTube ads coaching", slug="teach-google-ads-youtube-video-ads-one-to-one",
   one="One-to-one calls to learn or audit your own Google and YouTube ads.",
   long="Live one-to-one sessions covering Google and YouTube video advertising, from basics to optimisation and account management, with practical setup on your own account.",
   price_note="Prices on Fiverr", pk=[("Consultation", 30, "30-minute business and niche discussion"),
                      ("Mastering the basics", 545, "Account audit, 1-hour call and 2 video campaigns set up"),
                      ("Continuous development", 695, "Account audit, 2-hour call and 3 video campaigns set up")]),
 "meta-ads": dict(name="Facebook and Instagram ads", slug="set-up-and-manage-facebook-and-instagram-ads",
   one="Meta ad campaigns for leads, sales, traffic and engagement.",
   long="Facebook and Instagram campaigns set up or optimised for your goal, whether that’s leads, sales, website traffic, app installs or engagement, with interest, behaviour, retargeting and lookalike audiences.",
   price_note="Ad spend not included", pk=[("Starter", 105, "1 Facebook ad with a targeted audience, no management"),
                      ("Leads maker", 195, "1 optimised ad + 7 days management"),
                      ("Sky rocket", 495, "1 ad + 30 days management")]),
 "fb-page": dict(name="Facebook business page setup", slug="create-a-professional-facebook-business-page",
   one="A complete, optimised Facebook business page.",
   long="Page creation with buttons, settings and business details, optimisation, and on the full package a cover slider, social tabs, shop and automated responses.",
   price_note="Prices on Fiverr", pk=[("Basic page", 55, "Page creation, buttons, settings, basic details"),
                      ("Complete page", 145, "Creation, buttons, settings, business details and optimisation"),
                      ("Full branding", 295, "Complete page + cover slider, tabs, shop and auto-replies")]),
 "tiktok-ads": dict(name="TikTok ads", slug="set-up-and-manage-targeted-tiktok-ads-campaigns",
   one="TikTok campaigns for views, followers, traffic or leads.",
   long="Audience research, campaign, ad group and ad setup, budget and bidding, Spark Ads where needed, monitoring and reporting. Your TikTok ad budget is paid separately through your own Ads account.",
   price_note="Ad spend not included", pk=[("Setup", 65, "1 targeted TikTok Ads campaign"),
                      ("Growth", 155, "Multiple audiences and ads, testing, 7 days management"),
                      ("Advanced", 295, "2 campaigns with testing, retargeting and 14 days management")]),
 "seo-audit": dict(name="SEO and AI search visibility audit", slug="audit-your-website-for-seo-ai-search-visibility-and-growth-gaps",
   one="A prioritised audit of what’s holding your site back in Google and AI search.",
   long="Technical SEO, indexing, on-page, internal links, Core Web Vitals, schema, content and keyword gaps, backlinks, competitors and AI-search readiness, delivered as a prioritised action plan. Analysis only; implementation isn’t included.",
   price_note="Prices on Fiverr", pk=[("Full audit", 295, "Complete SEO, technical, backlink, competitor and AI search audit")]),
}


def price_glance():
    """Price table for the cost guide, built from GIGS so it stays in sync with Fiverr."""
    from gigs import PAGES
    rows = [("youtube-ads", "Any video, niche viewers worldwide"), ("shorts", "YouTube Shorts"),
            ("music", "Artists and labels"), ("podcast", "Podcast episodes"),
            ("multi", "2, 3 or 5 videos at once"), ("niche-targeted", "Viewers in the USA only"),
            ("google-ads", "Campaigns in your own Google Ads account")]
    out = ['<table class="price-glance"><thead><tr><th>Service</th><th>Starting package</th><th>Middle package</th><th>Top package</th></tr></thead><tbody>']
    for k, who in rows:
        g = GIGS[k]
        cells = "".join(f"<td><b>${pr}</b><br><span class=\"small\">{d}</span></td>" for _, pr, d in g["pk"])
        out.append(f'<tr><td><a href="/services/{PAGES[k]["page"]}.html">{g["name"]}</a><br><span class="small">{who}</span></td>{cells}</tr>')
    out.append("</tbody></table>")
    return "\n".join(out)


GROUPS = [
 ("YouTube promotion (ad spend included)", ["youtube-ads", "music", "shorts", "podcast", "multi", "niche-targeted", "organic"]),
 ("Google Ads on your own account", ["google-ads", "search-ads", "tracking", "consulting"]),
 ("Social ads and pages", ["meta-ads", "tiktok-ads", "fb-page"]),
 ("SEO", ["seo-audit"]),
]

def _r(text, user, cc, date, score=5):
    names = {"US": "United States", "GB": "United Kingdom", "CA": "Canada", "AU": "Australia", "IE": "Ireland",
             "DE": "Germany", "FR": "France"}
    return dict(text=text, user=user, country=names.get(cc, cc), date=date, score=score)

REVIEWS = [
 _r("Great results promoting my music video - It went from around 400 views to 9.2K in one week!", "melindaziji", "US", "Sep 2026"),
 _r("We use Mehr for all of our Youtube promotion and he always excels and works really hard!  We appreciate everything he does and would highly recommend him.", "ateamdan", "CA", "Dec 2026"),
 _r("He exceeded the promised amount of exposure on my two songs, and did so in a timely manner. Thanks for all your hard work on my behalf. I will certainly keep you in mind as a resource for the future.", "provotalent", "US", "Nov 2026"),
 _r("I have worked with this seller in the past and I was impressed so I had to come back to him again. He is amazing and very skilled with YouTube. Also all his work is 100% organic no bots. I recommend him to anyone needing authentic YouTube promotion", "bibiana200", "GB", "Oct 2026"),
 _r("He did an amazing job, and went beyond. And it really meant a lot to me how he said that I have amazing content. That got me emotional. I will gladly consider him again in the future.", "prevalentarts", "US", "Nov 2026"),
 _r("As an artist, getting your work seen by the right audience is everything. The promotional support on my recent release sparked incredible engagement, boosting my views and helping take my project's hype to the next level. Fast, creative, and insanely effective collaboration!", "transconduit", "US", "Oct 2026"),
 _r("The ad he created was great and exceeded expectations.", "joshuaoyinlola", "GB", "Sep 2026"),
 _r("Mehr A did a great job. He went above and beyond expectations. Would definitely recommend his services.", "ajay199100", "GB", "Nov 2026"),
 _r("He’s legit and the man! Over 10k views in under a week.", "nolekid1", "US", "Oct 2026", 4),
 _r("Worth the investment, thank you!", "tossedsallad1", "CA", "Nov 2026"),
 _r("Fast and consistent. If you want results go here!", "mark_soden", "US", "Nov 2026"),
 _r("I highly recommend. Thank you for your professionalism and your special, personal attention! I’ve tried it out, and I’ll be back.", "corewave", "FR", "Oct 2026"),
 _r("Results were as described. Thank you for your help.", "loredda", "US", "Nov 2026"),
 _r("Excellent delivery timeframe and outcome!", "larryli1", "AU", "Nov 2026"),
 _r("Exceeded expectations, once again! Terrific work!", "aaronross23", "US", "Sep 2026"),
]

FAQ = [
 ("Is your YouTube promotion safe for my channel?",
  'Yes. I promote videos with real, labelled ads through Google Ads, the same system YouTube’s own Promote tool uses. YouTube’s <a href="https://support.google.com/youtube/answer/3399767" rel="noopener">fake engagement policy</a> targets bots and views from people who never chose to watch, which I never use. <a href="/blog/is-youtube-promotion-safe.html">Read the full explanation</a>.'),
 ("Do you guarantee views or subscribers?",
  "No, and be careful with anyone who does. Ads put your video in front of the right people; how many watch, like or subscribe depends on your video. Packages describe the audience the ad reaches, not a promised number of views."),
 ("Can I target only the US, UK or Canada?",
  'Yes. The <a href="/services.html#niche-targeted">USA-targeted package</a> shows ads only to US viewers. For the UK, Canada or another country, message me on Fiverr before ordering and I’ll send a custom offer.'),
 ("Is the ad budget included in the price?",
  'For the promotion packages (video, music, Shorts, podcast, several videos, USA), yes: you only send the link. For Google Ads, Meta and TikTok setup on your own account, the price covers setup and management, and you pay the ad budget to the platform directly.'),
 ("How quickly does a campaign start?",
  "Ads go live once Google’s ad review approves your video. Google says most ads are reviewed within one business day, and I usually start work as soon as you send the link."),
 ("How will I know the views are real?",
  "In YouTube Studio, open Analytics and look at traffic sources. Views from my campaigns show up as YouTube advertising, with normal watch time and drop-off, and you get a campaign summary at the end."),
 ("What kind of videos can you promote?",
  "Music, vlogs, gaming, podcasts, tutorials, Shorts, product and business videos. The video must meet YouTube, Google Ads and Fiverr policies; drugs, gambling and explicit content aren’t accepted."),
 ("Why do I order through Fiverr?",
  "Fiverr holds your payment until the order is delivered, keeps all our messages in one place, and shows my full review history, so you can check my work before you pay."),
 ("Can you run ads for my business, not just YouTube?",
  'Yes. I set up and manage <a href="/services.html#search-ads">Google Search ads</a>, <a href="/services.html#meta-ads">Facebook and Instagram ads</a>, <a href="/services.html#tiktok-ads">TikTok ads</a> and <a href="/services.html#tracking">conversion tracking</a>, and I do <a href="/services.html#seo-audit">SEO audits</a>.'),
]

FAKE = "https://support.google.com/youtube/answer/3399767"
INVALID = "https://support.google.com/youtube/answer/10285842"
PROMOTE = "https://support.google.com/youtube/answer/12199105"
SHORTS3 = "https://support.google.com/youtube/answer/15424877"
RELATED = "https://support.google.com/youtube/answer/14075157"
PLAYBOOK = "https://services.google.com/fh/files/misc/youtube_promote_creator_playbook_us.pdf"
F = "https://www.fiverr.com/mehrali155/"
AUDIENCE = "https://support.google.com/youtube/answer/9314416"
LOCATION = "https://support.google.com/google-ads/answer/1722038"
TRANSLATE = "https://support.google.com/youtube/answer/4792576"

ADVIEWS = "https://support.google.com/youtube/answer/2375431"
REACH = "https://support.google.com/youtube/answer/9314355"
ENGAGE = "https://support.google.com/youtube/answer/12220281"
COUNTED = "https://support.google.com/youtube/answer/2991785"
FORMATS = "https://support.google.com/google-ads/answer/2375464"
PREMIERE = "https://support.google.com/youtube/answer/9080341"
PREMIERE_CUSTOM = "https://support.google.com/youtube/answer/10356739"
RELEASE = "https://support.google.com/youtube/answer/18736733"
CUSTOMSEG = "https://support.google.com/google-ads/answer/9805516"
SEGMENTS = "https://support.google.com/google-ads/answer/2497941"
VIDTARGET = "https://support.google.com/google-ads/answer/2454017"
ABTEST = "https://support.google.com/youtube/answer/13861714"
THUMBS = "https://support.google.com/youtube/answer/72431"
CREATIVE = "https://support.google.com/google-ads/answer/18061165"

TITLETIPS = "https://support.google.com/youtube/answer/12340300"
DESCTIPS = "https://support.google.com/youtube/answer/12948449"
TAGSHELP = "https://support.google.com/youtube/answer/146402"
TITLETRANS = "https://support.google.com/youtube/answer/6289575"

CHAPTERS = "https://support.google.com/youtube/answer/9884579"
ENDSCREEN = "https://support.google.com/youtube/answer/6388789"
CARDS = "https://support.google.com/youtube/answer/6140493"

ADREQ = "https://support.google.com/adspolicy/answer/10249050"
ADSTATUS = "https://support.google.com/google-ads/answer/1722129"
ADFIX = "https://support.google.com/google-ads/answer/1704381"
ADREVIEW = "https://support.google.com/google-ads/answer/1722120"

LOCTARGET = "https://support.google.com/google-ads/answer/1722043"
LANGTARGET = "https://support.google.com/google-ads/answer/1722078"

OVERDELIVERY = "https://support.google.com/google-ads/answer/1704443"
TOTALBUDGET = "https://support.google.com/google-ads/answer/10486938"
BUDGETCHANGE = "https://support.google.com/google-ads/answer/10487143"
VIDEOCAMP = "https://support.google.com/google-ads/answer/2375497"
VIDEOTIPS = "https://support.google.com/google-ads/answer/3013684"

YTSEGMENTS = "https://support.google.com/google-ads/answer/7181409"
DATASEGMENTS = "https://support.google.com/google-ads/answer/10569356"
FREQCAP = "https://support.google.com/google-ads/answer/6034106"

LINKYT = "https://support.google.com/google-ads/answer/3063482"
YTENGAGE = "https://support.google.com/google-ads/answer/12301500"
FOLLOWON = "https://support.google.com/google-ads/answer/16041562"

ARTICLES = [
 dict(gig="google-ads", path="/blog/youtube-subscribers-as-google-ads-conversions.html", short="Subscribers as Google Ads conversions",
  title="Count YouTube Subscribers as Google Ads Conversions",
  h1="How to count YouTube subscribers and follow-on views as Google Ads conversions",
  desc="Google Ads can track YouTube channel subscriptions and follow-on views as conversions and optimise a Demand Gen campaign for them. What you need, the setup steps, primary vs secondary actions and how to read the results. Based on Google Ads Help.",
  answer="<b>Short answer:</b> link your YouTube channel to Google Ads first. Google Ads then shows two conversion actions under the <b>Engagement</b> goal: <b>YouTube channel subscriptions</b> and <b>YouTube follow-on views</b>. To optimise for them, create a <b>Demand Gen</b> campaign and choose <b>YouTube engagements</b> as the campaign goal. Google suggests Maximize conversions for the first 14 days, and switching to Target CPA only once you have enough conversions (it gives 50 as an example).",
  published="2026-12-22", modified="2026-12-22", date_label="22 Dec 2026",
  body=f'''<h2>Why measure subscribers instead of views?</h2>
<p>Most YouTube promotion is judged by views. Views tell you the ad was watched, not whether anyone cared enough to come back. For a musician, podcaster or creator, the more useful question is often: did this ad bring me people who subscribed, or who went on to watch more of my videos?</p>
<p>Google Ads can now answer that directly. Its help page <a href="{YTENGAGE}" rel="noopener">About YouTube Engagements goals in Demand Gen</a> says that when a Google Ads account is linked to a YouTube channel, the account shows conversion actions for <b>YouTube channel subscriptions</b> and <b>YouTube follow-on views</b>, and that you can use them to measure results or as the goal a campaign optimises for.</p>
<h2>What each conversion means</h2>
<ul>
<li><b>YouTube channel subscriptions:</b> Google counts a conversion when someone clicked or viewed your ad and then subscribed to any YouTube channel linked to your Google Ads account, within the attribution period.</li>
<li><b>YouTube follow-on views:</b> counted when a viewer watches more videos on a linked channel after seeing your ad, whether that is the same video again or another one. Google’s page <a href="{FOLLOWON}" rel="noopener">About YouTube follow-on views</a> adds that every view counts, so one person watching several videos can produce several conversions. It lists a 30-day click-through window and a 3-day engaged-view window.</li>
</ul>
<p>Google also notes that subscription data is only available from 14 September 2022, or from the date your channel was linked, whichever is later. Linking today does not fill in your history.</p>
<h2>Before you start</h2>
<ul>
<li><b>Link the channel.</b> Both actions need the YouTube channel linked to the Google Ads account. If you haven’t done this, follow <a href="/blog/link-youtube-channel-to-google-ads.html">how to link your YouTube channel to Google Ads</a>.</li>
<li><b>Have an Engagement goal.</b> The follow-on views page says you need “Engagement” saved as a conversion goal and set as an account-default goal (Goals, Conversions, Summary, Edit goal).</li>
<li><b>Access level.</b> Google says you need manager access to the account to change these conversion settings.</li>
</ul>
<h2>How to set up a campaign that optimises for subscribers</h2>
<p>Following Google’s steps:</p>
<ol>
<li>In Google Ads, go to <b>Campaigns</b> and select the plus button, then <b>New campaign</b>.</li>
<li>Choose <b>Create a campaign without guidance</b>.</li>
<li>Select <b>Demand Gen</b> as the campaign type and continue.</li>
<li>Under “Campaign goal”, select <b>YouTube engagements</b>.</li>
<li>Finish the campaign as usual: budget, audience, ads.</li>
</ol>
<p>Google says that with this goal the campaign serves only on YouTube inventory. It doesn’t serve on Google video partners or to signed-out YouTube viewers, because signed-in viewers are the ones who can subscribe. The ads also get format changes, for example the call-to-action button is replaced with a subscribe button.</p>
<h2>Primary or secondary: subscribers, follow-on views, or both</h2>
<p>Each conversion action can be <b>primary</b> (used for bidding and reporting) or <b>secondary</b> (reporting only). According to Google, subscriptions default to primary and follow-on views default to secondary, so out of the box a campaign optimises for subscribers. You can make both primary, or swap them, in the Engagement goal settings.</p>
<p>One warning from the same page is worth acting on: Performance Max campaigns also serve on YouTube and optimise for all account-default primary goals, including subscriptions, unless the campaign is set to campaign-specific goals. If you run Performance Max for sales or leads, check its goal settings after you add the Engagement goal.</p>
<h2>Google’s best practices, in plain terms</h2>
<ul>
<li><b>Bidding:</b> start with Maximize conversions for the first 14 days. Move to Target CPA only once you have enough conversions; Google gives 50 as an example.</li>
<li><b>Audience:</b> use audience segments that match your channel’s content. Fans of similar artists or topics are a good start; see <a href="/blog/target-youtube-ads-fans-of-similar-artists.html">how to target fans of similar artists</a>.</li>
<li><b>Creative:</b> use videos made to attract new viewers, in a mix of lengths and formats: short, long and vertical.</li>
<li><b>Landing page:</b> use your channel URL or a playlist URL as the final URL, so people land where subscribing and watching more is easy.</li>
</ul>
<h2>How to read the results</h2>
<p>Look at <b>Conversions</b> and <b>Cost per conversion</b>. If subscriptions are secondary, they appear in the “All conversions” column instead. Compare that cost with what you were paying per view before: a cheap view that never leads to a subscriber is not really cheaper. For the YouTube Studio side, see <a href="/blog/youtube-ad-views-in-analytics.html">how ad views show in YouTube Analytics</a>. This goal is about channel growth; it doesn’t replace a views campaign when the aim is simply reach for one release.</p>
<h2>Want it set up for you?</h2>
<p>I can <a href="/services/google-ads-for-youtube.html">set up Google Ads for your YouTube videos</a> in your own account, including the channel link, conversion goals and targeting; you pay your ad budget directly to Google. To just send a link with ad spend included, see <a href="/services/youtube-video-promotion.html">YouTube video promotion</a>. Real ads only: no bots, view exchanges or guaranteed subscriber numbers.</p>''',
  faq=[("Can Google Ads track YouTube subscribers as conversions?", "Yes. Once your YouTube channel is linked to your Google Ads account, Google Ads Help says the account shows a YouTube channel subscriptions conversion action, and a Demand Gen campaign can optimise for it with the YouTube engagements goal."),
       ("What are YouTube follow-on views in Google Ads?", "A conversion action that counts views of a linked channel’s videos after someone saw your ad. Google Ads Help says every view counts, with a 30-day click-through and 3-day engaged-view conversion window."),
       ("Why don’t I see subscriber conversions for older campaigns?", "Google Ads Help says subscription conversion data is only available from 14 September 2022 or from the date your channel was linked to the Ads account, whichever is later.")],
  cta=("Want a campaign that aims for subscribers, not just views?", "I set up YouTube campaigns in your own Google Ads account, including the channel link and conversion goals, from $155. You pay your ad budget directly to Google.", "set-up-google-ads-for-your-youtube-videos", "See Google Ads setup on Fiverr")),
 dict(gig="google-ads", path="/blog/link-youtube-channel-to-google-ads.html", short="Link your YouTube channel to Google Ads",
  title="Link YouTube to Google Ads and Allow Only Linked Accounts",
  h1="How to link your YouTube channel to Google Ads, and only let linked accounts use your videos in ads",
  desc="Link a YouTube channel to Google Ads in YouTube Studio or Data manager, then turn on the setting that only lets linked Google Ads accounts use your videos as ads. Steps, admin access and fixes, from Google Ads Help.",
  answer="<b>Short answer:</b> in <b>YouTube Studio</b>, go to Settings, Channel, Advanced settings and select <b>Link account</b>. Enter a name for the link and your 10-digit Google Ads customer ID, choose the permissions, then save. The link is active once the Google Ads account approves it. You can also start from Google Ads under Tools, <b>Data manager</b>, YouTube. Either way, your Google Ads login needs administrative access. To stop <b>unlinked</b> accounts from using your videos as ads, YouTube Partner Program channels can turn on the linked-accounts-only setting on the same Advanced settings tab.",
  published="2026-12-20", modified="2026-12-29", date_label="29 Dec 2026",
  body=f'''<h2>Why link your channel before running YouTube ads?</h2>
<p>You can advertise a public YouTube video without linking anything. But a link between your channel and your Google Ads account unlocks the features that make paid promotion easier to judge and to repeat. Google’s help page <a href="{LINKYT}" rel="noopener">Link YouTube channels or videos and Google Ads accounts</a> says the channel owner can make these available to the linked Google Ads account:</p>
<ul>
<li><b>View counts:</b> organic (non-paid) metrics for your videos, so you can see what happened beyond the paid views.</li>
<li><b>Data segments:</b> lists built from viewers’ past interactions with your channel, previously called remarketing lists. This is what lets you show your next release to people who watched your last one.</li>
</ul>
<p>For linked videos, Google also lists <b>engagement</b>: earned actions metrics from video ads, and using channel engagements such as subscriptions as conversion actions in Google Ads.</p>
<p>Linking is not a control handover. Google says linking doesn’t give the channel owner control over the Google Ads account, and doesn’t let the advertiser add, delete or modify videos on the channel.</p>
<h2>Before you start</h2>
<ul>
<li><b>Admin access in Google Ads.</b> Google says the Google Ads account needs administrative access, otherwise you won’t be able to link. You can check your level, or who has admin access, on the Account access page.</li>
<li><b>Your customer ID.</b> The 10-digit number shown at the top of Google Ads. You’ll need it if you link from YouTube Studio.</li>
<li><b>Same login helps.</b> If the channel and the Google Ads account use the same email, Google Ads can identify you as the channel owner and link straight away. If they use different emails, someone has to approve a request.</li>
<li><b>Personalised ads.</b> Google notes that if personalised ads are turned off on a channel, earned action reports and data segments won’t be available for its videos.</li>
</ul>
<h2>Option 1: link from YouTube Studio (Google’s recommended way)</h2>
<ol>
<li>In YouTube Studio, open <b>Settings</b>.</li>
<li>Select <b>Channel</b>, then the <b>Advanced settings</b> tab.</li>
<li>Select <b>Link account</b>.</li>
<li>Enter a name for the link, the Google Ads customer ID, and choose which permissions to grant.</li>
<li>Select <b>Done</b>, then <b>Save</b>.</li>
</ol>
<p>The channel is linked once the owner of the Google Ads account approves the request. In Google Ads that request appears under Tools, Data manager, YouTube, <b>Manage and link</b>, on the “Received” tab, where you select View request and then Approve.</p>
<h2>Option 2: link from Google Ads</h2>
<ol>
<li>Open the <b>Tools</b> menu and go to <b>Data manager</b>.</li>
<li>On the “Connected products” tab, select <b>+ Connect product</b>, then <b>YouTube</b>.</li>
<li>Select <b>Add channel</b> (or the plus button if you already have one), then <b>Link channel</b>.</li>
<li>Search for the channel or paste its URL and select Next.</li>
<li>If you are recognised as the owner, add a link name, choose what data to share, review the summary and select <b>Link</b>. If not, enter the channel owner’s email address and send the request; the link starts once they approve it.</li>
</ol>
<p>Google adds that if a request from Google Ads is pending, the channel owner can accept it from the email notification or from the notification icon in YouTube Studio.</p>
<h2>If the link doesn’t work</h2>
<p>Google’s troubleshooting list on the same page covers the usual causes:</p>
<ul>
<li><b>No admin access</b> on the Google Ads side.</li>
<li><b>A pending request</b> nobody has accepted yet.</li>
<li><b>“Channel already linked” or “something went wrong”</b>: clear cache and cookies, try a private window, another browser or another network.</li>
<li><b>“Remove existing video links or link requests for this YouTube channel”</b>: usually a previously linked video that is now Private. Temporarily set it to Unlisted, unlink or withdraw it in Data manager, link the channel, then set the video back to Private.</li>
<li><b>Campaign not seeing the channel yet</b>: Google suggests allowing up to 24 hours for the systems to synchronise.</li>
</ul>
<h2>Limits, unlinking and the “linked accounts only” setting</h2>
<p>Google says one Google Ads account can link up to 10,000 YouTube channels, and one channel can link up to 300 Google Ads accounts, so linking an advertiser or helper account doesn’t block anyone else. To unlink, use Studio (Settings, Channel, Advanced settings, Unlink, Save) or Google Ads Data manager (Manage and link, Unlink).</p>
<h2>How to only let linked accounts use your channel’s videos for ads</h2>
<p>Anyone with a Google Ads account can normally use a public or unlisted YouTube video as an ad. If you don’t want that, Google’s help page describes a setting called <b>Only allow linked Google Ads accounts to use videos as ads</b>. Here is what it says about it:</p>
<ul>
<li><b>Who has it:</b> channels in the YouTube Partner Program. If your channel isn’t in the programme yet, you won’t see the option.</li>
<li><b>Where it is:</b> YouTube Studio, then <b>Settings</b>, <b>Channel</b>, <b>Advanced settings</b>, the same tab where you link accounts.</li>
<li><b>What it does:</b> it stops unlinked Google Ads accounts from using your channel’s videos as ads. To run ads with your content after that, the channel or the specific video has to be linked to the Google Ads account.</li>
<li><b>The warning:</b> once it’s on, ads already running from unlinked accounts stop running.</li>
</ul>
<p>So the safe order is: list every Google Ads account that runs ads for your videos (yours, a label’s, a manager’s or a promoter’s), link each one using Option 1 or 2 above, then turn the setting on. If someone you work with says their campaign stopped right after you changed it, a missing link is the first thing to check.</p>
<p>One thing this setting doesn’t cover: the Google Ads account used by <b>Promote</b> in YouTube Studio. YouTube’s <a href="https://support.google.com/youtube/answer/16869853" rel="noopener">Troubleshoot issues with Promote</a> page says linking a Google Ads account for Promote is separate from product linking, and is managed under Settings, Promotions.</p>
<h2>What to do once you’re linked</h2>
<p>With view counts and segments available, build a past-viewer audience for your next upload (see <a href="/blog/retarget-youtube-viewers-google-ads.html">how to retarget people who watched your videos</a>) and read paid and organic traffic side by side in <a href="/blog/youtube-ad-views-in-analytics.html">YouTube Analytics</a>. If you are still deciding between YouTube’s own Promote tool and a full campaign, read <a href="/blog/youtube-promote-vs-google-ads.html">YouTube Promote vs Google Ads</a>.</p>
<h2>Want it set up for you?</h2>
<p>I can <a href="/services/google-ads-for-youtube.html">set up Google Ads for your YouTube videos</a> in your own account, including the channel link, targeting and budget; you pay your ad budget directly to Google. To just send a link with ad spend included, see <a href="/services/youtube-video-promotion.html">YouTube video promotion</a>. Real ads only: no bots, view exchanges or guaranteed numbers.</p>''',
  faq=[("Do I have to link my YouTube channel to run YouTube ads?", "No, you can advertise a public video without a link. Linking adds features: organic view counts for your videos, data segments built from your channel’s viewers, and, for linked videos, earned actions metrics, according to Google Ads Help."),
       ("Why can’t I link my YouTube channel to Google Ads?", "The most common reason in Google Ads Help is missing administrative access on the Google Ads account. Other causes are a pending request nobody has accepted, browser cache issues, or an old link to a video that is now Private."),
       ("How do I only let linked accounts use my channel’s videos for ads?", "If your channel is in the YouTube Partner Program, go to YouTube Studio, Settings, Channel, Advanced settings and turn on the option that only allows linked Google Ads accounts to use your videos as ads. Google Ads Help warns that ads from unlinked accounts stop when it’s on, so link every account that runs ads for you first."),
       ("Can the person managing my ads delete my videos after linking?", "No. Google Ads Help says linking doesn’t let the advertiser add, delete or modify videos on the linked channel, and doesn’t give the channel owner control over the Google Ads account. You can unlink at any time.")],
  cta=("Want your channel linked and your first campaign built?", "I set up YouTube video campaigns in your own Google Ads account, including the channel link and targeting, from $155. You pay your ad budget directly to Google.", "set-up-google-ads-for-your-youtube-videos", "See Google Ads setup on Fiverr")),
 dict(gig="google-ads", path="/blog/retarget-youtube-viewers-google-ads.html", short="Retarget people who watched your videos",
  title="How to Retarget People Who Watched Your YouTube Videos (YouTube Data Segments)",
  h1="How to show YouTube ads to people who already watched your videos: YouTube data segments explained",
  desc="Show your next YouTube ad to people who already watched your videos or visited your channel. How YouTube data segments work in Google Ads, the 100-viewer minimum, the 540-day limit, setup steps and frequency caps. Based on Google Ads Help.",
  answer="<b>Short answer:</b> link your YouTube channel to Google Ads with data collection turned on, then create a <b>YouTube users</b> segment in Audience manager. Choose the channel or video, the viewer action and how many days people stay in the segment (up to 540). Once at least 100 viewers have interacted, you can add the segment to a video campaign, for example to show a new release to people who watched your last one.",
  published="2026-12-18", modified="2026-12-18", date_label="18 Dec 2026",
  body=f'''<h2>Why retarget your own viewers?</h2>
<p>People who already watched one of your videos, or visited your channel, have shown some interest in what you make. When you release the next single, episode or tutorial, they are often a sensible first audience to show it to, alongside new viewers who have never seen you before. Google Ads lets you do this with <b>YouTube data segments</b>, part of what Google calls “your data segments”.</p>
<p>Google’s overview <a href="{DATASEGMENTS}" rel="noopener">About your data segments</a> describes the YouTube option as showing ads to people who have interacted with your videos or YouTube channel as they use YouTube and browse Display Network videos, websites and apps.</p>
<h2>Before you start: what has to be in place</h2>
<p>Google’s page <a href="{YTSEGMENTS}" rel="noopener">Use your data segments to advertise on YouTube</a> lists a few requirements. Check them first, because most “my segment is empty” problems come from one of these:</p>
<ul>
<li><b>Link the channel.</b> Your YouTube channel or videos must be linked to your Google Ads account, and data collection must be enabled while linking.</li>
<li><b>Personalised ads.</b> Google says targeting viewers who interacted with your channel or video won’t work if personalised ads are turned off in your YouTube account settings.</li>
<li><b>Not “Made for Kids”.</b> The channel and video content must not be marked as Made for Kids, and videos with sensitive content aren’t eligible.</li>
<li><b>Policy.</b> The videos used to build segments must comply with Google’s personalised advertising policy.</li>
<li><b>Size and status.</b> The list status should be Open, with a minimum of 100 active users on it.</li>
</ul>
<h2>How to create a YouTube data segment</h2>
<p>Following Google’s steps on the same help page:</p>
<ol>
<li>In Google Ads, open the <b>Tools</b> menu, then <b>Shared library</b> and <b>Audience manager</b>.</li>
<li>Select the plus button, then <b>YouTube users</b>.</li>
<li>Name the segment clearly, for example “Watched last single, 90 days”.</li>
<li>Choose the linked YouTube channel or video.</li>
<li>Pick the viewer action from the <b>Action</b> drop-down and enter the membership duration in days. Google says the maximum is 540 days, and that people stay in the segment for no longer than the duration you set.</li>
<li>Under <b>Pre-fill options</b>, choose whether to start with people who matched the action in the past 30 days or with an empty list. Pre-filling means a segment for a video that already has viewers can be usable much sooner.</li>
<li>Select <b>Continue</b>. Google notes that once the segment has interactions from at least 100 viewers, you can use it in campaigns from the “Your data segments” tab.</li>
</ol>
<h2>How to use it for a release</h2>
<ul>
<li><b>Keep it in its own campaign or ad group.</b> A separate ad group for “past viewers” lets you compare its cost and view rate with your new-audience targeting, instead of mixing the two.</li>
<li><b>Keep targeting broad.</b> Google warns that when you combine several targeting methods, all of them apply, which may significantly restrict impressions. A small segment plus narrow topics and a narrow age range can end up reaching almost nobody.</li>
<li><b>Match the duration to your release rhythm.</b> If you release every month or two, a shorter window keeps the segment to recent viewers; for a slower schedule, a longer window keeps more people in it.</li>
<li><b>Pair it with the right country settings.</b> If you only want viewers in the US, UK or Canada, the campaign’s location settings still apply. See our guide to <a href="/blog/youtube-ads-location-targeting-us-uk-canada.html">location and language settings</a>.</li>
</ul>
<h2>Don’t show the same ad too often</h2>
<p>A retargeting audience is smaller than a new-viewer audience, so the same people can see your ad repeatedly. Google’s page <a href="{FREQCAP}" rel="noopener">Use frequency capping</a> says Video campaigns can cap impressions, views, or both, per day, week or month, set at campaign level under <b>Additional settings</b>. Google also notes that if the same videos run in other Video campaigns, those impressions and views count towards the cap, and that the cap applies to in-stream and bumper ads. For budget pacing over a release window, see <a href="/blog/youtube-ads-budget-release-week.html">daily vs campaign total budget</a>.</p>
<h2>What this can’t do</h2>
<p>A data segment changes who sees the ad, not whether they like the video. If past viewers skip it, the fix is usually the opening seconds and thumbnail, covered in <a href="/blog/youtube-thumbnail-and-hook-before-ads.html">fix your thumbnail and hook before paying for ads</a>. Results show up in YouTube Analytics like any other ad traffic; see <a href="/blog/youtube-ad-views-in-analytics.html">how ad views show in Analytics</a>.</p>
<h2>Want it set up for you?</h2>
<p>I can <a href="/services/google-ads-for-youtube.html">set up Google Ads for your YouTube videos</a> in your own account, including linking the channel, building past-viewer segments and setting sensible frequency caps; you pay your ad budget directly to Google. If you would rather just send a link with ad spend included, see <a href="/services/youtube-video-promotion.html">YouTube video promotion</a>. Real ads only: no bots, view exchanges or guaranteed numbers.</p>''',
  faq=[("How many viewers does a YouTube data segment need before I can use it?", "Google Ads Help says you can use the segment in campaigns once it has interactions from at least 100 viewers, and the list should be Open with a minimum of 100 active users."),
       ("How long can people stay in a YouTube data segment?", "You set the membership duration in days when you create the segment. Google Ads Help says the maximum is 540 days."),
       ("Why is my YouTube viewer segment not filling?", "Common causes listed by Google Ads Help: the channel isn't linked with data collection enabled, personalised ads are turned off in the YouTube account settings, or the channel or videos are marked as Made for Kids or contain sensitive content.")],
  cta=("Want your past viewers to see your next video?", "I set up YouTube video campaigns in your own Google Ads account, including viewer segments and frequency caps, from $155. You pay your ad budget directly to Google.", "set-up-google-ads-for-your-youtube-videos", "See Google Ads setup on Fiverr")),
 dict(gig="google-ads", path="/blog/youtube-ads-budget-release-week.html", short="Budget and schedule for a release week",
  title="YouTube Ads Budget for a Release Week: Daily vs Campaign Total Budget",
  h1="How to set a YouTube ads budget and schedule for a release week: daily vs campaign total budget",
  desc="Daily or campaign total budget for a YouTube video campaign around a release? How each one spends, the 2x daily and 30.4x monthly limits, start and end dates, ad schedules and the edits to avoid. Based on Google Ads Help.",
  answer="<b>Short answer:</b> for a fixed release window, a <b>campaign total budget</b> with a start and end date is the simplest choice: Google tries to spend it evenly over the dates and never charges more than the total. Pick it when you create the campaign, because the budget type can’t be changed later. If you want to adjust spend day by day, use an <b>average daily budget</b>, knowing that a single day can spend up to twice that amount.",
  published="2026-12-17", modified="2026-12-17", date_label="17 Dec 2026",
  body=f'''<h2>Why the budget setting matters for a release</h2>
<p>A single, an album focus track or a big video usually has a clear window: the days before release, release day and the week or two after. How your budget is set decides how evenly the money is spread across that window, and whether you can change course once you see how people respond. Google Ads gives video campaigns two budget types, and they behave quite differently.</p>
<p>Google’s guide to <a href="{VIDEOCAMP}" rel="noopener">creating a Video campaign</a> says you can choose a <b>campaign total budget</b> for the whole campaign, or a <b>daily budget</b>, the average amount you want to spend each day. A start and end date is required if you use a campaign total budget.</p>
<h2>How an average daily budget spends</h2>
<p>An average daily budget is not a hard cap per day. Google’s page <a href="{OVERDELIVERY}" rel="noopener">About overdelivery and your average daily budget</a> says a campaign might spend up to twice its average daily budget on a given day, and that by the end of the month you will have spent no more than 30.4 times the average daily budget. Google adds that it may serve more than these limits but you don’t pay for the extra.</p>
<p>For a release this has two consequences:</p>
<ul>
<li><b>Busy days can take more.</b> If release day draws more viewers, the campaign can spend more that day and less on quieter days.</li>
<li><b>Changes act fast.</b> According to <a href="{BUDGETCHANGE}" rel="noopener">How budget changes take effect</a>, a new average daily budget is applied immediately. On the day you change it, the daily limit is based on the highest budget you set that day, so raising and then lowering the budget the same morning can still allow up to twice the higher figure.</li>
</ul>
<h2>How a campaign total budget spends</h2>
<p>With a total budget you enter one amount and the dates. Google’s Video campaign guide says it will try to spend the total evenly over the campaign, and you are billed up to the amount you entered. The page <a href="{TOTALBUDGET}" rel="noopener">About campaign total budgets</a> adds a few rules worth knowing before release week:</p>
<ul>
<li>There is no daily spending limit, and you will never be charged more than the total budget.</li>
<li>The minimum period is 3 days. Google lists YouTube campaigns among those that can use total budgets and says that for Demand Gen and YouTube the dates can run up to a year.</li>
<li>You can’t change the budget type after a campaign is created, and existing campaigns can’t switch from an average daily budget to a total budget. Decide before you launch.</li>
<li>If you change the total or the end date, the remaining budget is spread again over the remaining days. Google recommends keeping edits to a minimum because frequent changes can disrupt optimisation and cause uneven spend.</li>
</ul>
<h2>Which one fits your release?</h2>
<ul>
<li><b>Fixed amount, fixed dates:</b> a campaign total budget. You know the most you can be charged, and spend is paced across the window without you watching it every day.</li>
<li><b>You want to react day by day:</b> an average daily budget. You can raise it when a video is holding viewers and lower it when it isn’t, as long as you remember the 2x daily allowance.</li>
<li><b>Several videos from the same release:</b> one campaign per video, or one ad group per video, makes it easy to see which one deserves more budget. Our guide to <a href="/blog/promote-album-or-video-series-youtube.html">promoting an album or video series</a> covers how to order and compare them.</li>
</ul>
<h2>Start and end dates, and ad schedules</h2>
<p>Set the start date for the day the video is public, or the day of the <a href="/blog/youtube-premiere-music-video-release.html">YouTube Premiere</a> if you are using one, and make sure the video is Public or Unlisted before then so the ad can be reviewed. The end date closes the window; for a total budget it also sets how the money is paced.</p>
<p>Ad schedules are optional. In Google’s Video campaign guide they sit under <b>Additional settings</b>, alongside devices and frequency capping. Google’s <a href="{VIDEOTIPS}" rel="noopener">tips for optimising a Video campaign</a> say the schedule setting lets you choose certain hours or days of the week for your ads and control how long the campaign runs. If you schedule only a few hours a day, the same budget has fewer hours to spend in, so check delivery after the first day.</p>
<h2>Give it time before judging</h2>
<p>Google’s tips page suggests scheduling an in-stream ad to run for one month, and notes that rising cost per view after a couple of weeks live could be a sign of creative fatigue. It also says trends in view rate matter more than a single snapshot. For a release, that means judging the campaign on several days of data rather than on release day alone, and refreshing the ad cut if costs climb later. To read the results correctly, see <a href="/blog/youtube-ad-views-in-analytics.html">how YouTube ad views show in Analytics</a> and the <a href="/blog/youtube-ads-campaign-checklist.html">YouTube ad campaign checklist</a>.</p>
<h2>Want it set up for you?</h2>
<p>I can <a href="/services/google-ads-for-youtube.html">set up Google Ads for your YouTube videos</a> in your own account, with the budget type, dates, targeting and schedule chosen for your release; you pay your ad budget directly to Google. If you would rather send a link and have the ad spend included, my <a href="/services/music-video-promotion.html">music video promotion</a> runs Google Ads aimed at music fans. Real ads only: no bots, view exchanges or guaranteed numbers.</p>''',
  faq=[("Can a YouTube ad campaign spend more than its daily budget?", "Yes, on a single day. Google Ads Help says a campaign with an average daily budget might spend up to twice that amount on a given day, but by the end of the month you won’t be charged more than 30.4 times the average daily budget."),
       ("Can I switch a video campaign from a daily budget to a campaign total budget?", "No. Google Ads Help says the budget type can’t be changed after a campaign is created, so choose a campaign total budget when you build the campaign if you want one."),
       ("What is the shortest campaign total budget I can set?", "Google Ads Help says the minimum time period for a campaign total budget is 3 days, and a start and end date are required.")],
  cta=("Want your release campaign set up properly?", "I set up and manage YouTube video campaigns in your own Google Ads account, from $155. You pay your ad budget directly to Google.", "set-up-google-ads-for-your-youtube-videos", "See Google Ads setup on Fiverr")),
 dict(gig="niche-targeted", path="/blog/youtube-ads-location-targeting-us-uk-canada.html", short="Location targeting for US, UK and Canada",
  title="How to Show YouTube Ads Only in the US, UK or Canada",
  h1="How to show YouTube ads and promotions only to viewers in the US, UK or Canada",
  desc="Show a YouTube ad or a Promote campaign only to viewers in the US, UK or Canada: country targeting in YouTube Studio Promote, Presence vs Presence or Interest in Google Ads, exclusions and language. Based on YouTube and Google Ads Help.",
  answer="<b>Short answer:</b> in your campaign’s <b>Locations</b> setting, choose the country (or states, provinces, regions or cities) you want. Where Google Ads shows <b>Location options</b>, the default is <b>Presence or Interest</b>, which can also reach people elsewhere who are interested in that place. If you only want viewers who are actually in the US, UK or Canada, choose <b>Presence</b>. Then match the language setting to the language of your video and check the location report after a few days. Using <b>Promote</b> in YouTube Studio instead? Pick the country in its <b>Targeting</b> step.",
  published="2026-12-16", modified="2026-12-30", date_label="30 Dec 2026",
  body=f'''<h2>Why location settings matter so much for country-targeted ads</h2>
<p>If you want a US, UK or Canadian audience, the location setting is the part of a campaign that decides who can see your ad at all. Get it slightly wrong and your budget can go to people in other countries, and your YouTube Analytics will still show most views coming from somewhere you didn’t intend. Google’s page on <a href="{LOCTARGET}" rel="noopener">targeting ads to geographic locations</a> explains that you can target whole countries, areas within a country, a radius around a place, or location groups.</p>
<p>It also comes with an honest warning: location targeting is based on signals such as people’s settings, devices and behaviour, it is Google’s “best effort”, and 100% accuracy isn’t guaranteed. A small share of views from other countries is normal; a large share usually means a setting is off.</p>
<h2>Choosing countries in YouTube Promote</h2>
<p>If you promote a video from YouTube Studio rather than building a campaign in Google Ads, the country choice sits inside the promotion itself. YouTube’s help page <a href="https://support.google.com/youtube/answer/16869935" rel="noopener">Create &amp; manage promotions on YouTube</a> lists the steps: in Studio go to <b>Content</b>, open the <b>Promotions</b> tab, click <b>New Promotion</b>, choose a goal and a video, then in <b>Targeting</b> define the <b>language, country, age, gender or interests</b> of the viewers you want to reach, and finally set a budget and end date. So to keep a promotion to the US, UK or Canada, add only that country in the Targeting step and set the language to the language of your video.</p>
<p>Three points from the same page help you set expectations. Within the targeting you choose, YouTube says your promoted video is shown to people who are most likely to engage with your channel. The promotion runs as a YouTube Ads campaign billed through the Google Ads account you link in Studio, and only one Google Ads account can be linked to the Promotions tab at a time. And if you want to change the countries later, open <b>Details</b> on the running promotion, change the settings and save. The Promote steps on that page list a country choice but none of the advanced location options described below, so if you need tighter control, such as Presence-only targeting, separate budgets per country or city-level targeting, build the campaign in Google Ads instead. The differences are covered in <a href="/blog/youtube-promote-vs-google-ads.html">YouTube Promote vs Google Ads</a>.</p>
<h2>Presence vs Presence or Interest</h2>
<p>Google’s <a href="{LOCATION}" rel="noopener">About advanced location options</a> page describes two ways to include a location:</p>
<ul>
<li><b>Presence or Interest</b> (the default and recommended option): reaches people who are likely to be in, or regularly in, your targeted location, <i>and</i> people who have shown interest in it. Interest can come from search terms, recent visits, or content they view about the place.</li>
<li><b>Presence</b>: reaches only people who are likely to be located, or regularly located, in the locations you’ve targeted.</li>
</ul>
<p>Google gives an example: a bakery in Paris targeting Paris can, by default, also reach people elsewhere who have shown interest in Paris bakeries. For a creator or an artist who wants viewers <i>in</i> the US, UK or Canada, that wider reach is often not what you want. Google’s own page says to consider Presence when you only want people in specific locations and not people elsewhere who are interested in them. The trade-off is fewer impressions: Google notes that most campaigns see a decrease when they move away from the default.</p>
<p>One detail to know: the page says these advanced options apply to the Search Network, the Display Network and Demand Gen. If you promote a video through a campaign type that shows a <b>Location options</b> section under Locations, you can choose there. If you don’t see it for your campaign type, the campaign uses its standard location targeting, so the country list you pick is your main control.</p>
<h2>Exclusions</h2>
<p>You can also exclude places. By default, an exclusion stops your ads from showing to people <b>likely to be located</b> in the excluded area. Google notes that people located outside those areas may still see your ads. Exclusions are useful when you target a large region but want to leave out part of it, for example targeting Canada for an English release while running Quebec as its own French campaign.</p>
<h2>Countries, regions or cities?</h2>
<ul>
<li><b>Whole country</b> suits a release, a channel launch or a product sold nationwide. It gives the campaign the most room to find viewers.</li>
<li><b>States, provinces or UK nations and regions</b> suit a tour, a regional scene or a business that only serves certain areas.</li>
<li><b>Cities or a radius</b> suit a show, a venue or a local business. Google says it only allows locations that meet minimum privacy thresholds; for example, radius targeting under 1 km isn’t allowed.</li>
</ul>
<p>Targeting the US, UK and Canada together in one campaign is possible, but separate campaigns per country make the reports easier to read and let you set a budget for each market. US viewers usually cost more to reach than a worldwide audience, so a US-only campaign often needs a larger share of the budget; more on that in <a href="/blog/get-us-viewers-on-youtube.html">how to get US viewers on YouTube</a>.</p>
<h2>Match the language to the video</h2>
<p>Location and language are separate settings. Google’s <a href="{LANGTARGET}" rel="noopener">About language targeting</a> page says that on YouTube, ads can be shown based on the languages a person understands, using the language they set on the YouTube homepage plus signals such as browser language, location and browsing history. In practice: an English video should target English speakers, and a French video for Quebec should target French. The same page notes that from September 2026 the campaign language setting is being removed for Search campaigns, but language settings still apply to YouTube within Performance Max, so don’t assume the setting has disappeared everywhere.</p>
<h2>Check where your views actually came from</h2>
<p>After the campaign has run for a few days, check two places. In Google Ads, the locations report shows where ad interactions happened. In YouTube Studio, the Geography view in Analytics shows viewers by country. If a large share is outside your target countries, check whether the campaign is on Presence or Interest, whether you added the right locations, and whether the language setting matches. Our guide to <a href="/blog/youtube-ad-views-in-analytics.html">how YouTube ad views show in Analytics</a> explains which numbers come from ads.</p>
<h2>Want country targeting done for you?</h2>
<p>I run <a href="/services/usa-youtube-promotion.html">USA-targeted YouTube promotion</a> through Google Ads with ad spend included, and I can set up custom offers for the UK or Canada; see the <a href="/blog/youtube-promotion-uk-artists-creators.html">UK</a> and <a href="/blog/youtube-promotion-canada-artists-creators.html">Canada</a> guides first. If you’d rather keep the budget and settings in your own account, I can <a href="/services/google-ads-for-youtube.html">set up Google Ads for your YouTube videos</a> with the location and language options configured for your market. Real ads only: no bots, view exchanges or guaranteed numbers.</p>''',
  faq=[("How do I show a YouTube promotion only to viewers in one country?", "In YouTube Studio, open Content, then the Promotions tab, and create a new promotion. In the Targeting step, YouTube Help says you can define the language, country, age, gender or interests of the viewers you want; add only the country you want, such as the United States, then set your budget and end date."),
       ("What is the difference between Presence and Presence or Interest in Google Ads?", "Google Ads Help says Presence or Interest, the default, reaches people in or regularly in your targeted locations plus people who have shown interest in them. Presence reaches only people who are likely to be located, or regularly located, in the targeted locations."),
       ("Why do my US-targeted YouTube ads show views from other countries?", "Google says location targeting is a best effort based on signals like settings, devices and behaviour, so 100% accuracy isn’t guaranteed. If many views come from elsewhere, check whether the campaign uses Presence or Interest, which can also reach people outside the country who are interested in it."),
       ("Should I target the US, UK and Canada in one campaign or separately?", "Either works, but separate campaigns let you set a budget for each country and see clearly how each audience responds, which matters because costs differ between countries.")],
  cta=("Want your video shown to viewers in the US?", "Google Ads shown only to viewers in the USA, ad spend included, from $125. Message me for a UK or Canada custom offer.", "do-targeted-countries-youtube-promotion", "See USA promotion on Fiverr")),
 dict(gig="google-ads", path="/blog/youtube-video-ad-disapproved-or-limited.html", short="Video ad disapproved or limited?",
  title="YouTube Video Ad Disapproved or Limited? What It Means and How to Fix It",
  h1="YouTube ad or promotion “Limited” or disapproved? What the status means and how to fix it",
  desc="Why a YouTube promotion says Active (Limited), Pending or Disapproved in YouTube Studio, what Eligible (limited) means in Google Ads, and how to fix the video, resubmit or appeal. Based on YouTube and Google Ads Help.",
  answer="<b>Short answer:</b> open the <b>Ads</b> page in Google Ads, hover over the ad’s status or turn on the <b>Policy details</b> column to see which policy was flagged. Fix the video or the ad, then <b>save</b> it: saving sends it back for review automatically. If you believe the decision is wrong, or you’ve already fixed it, file an <b>appeal</b> in Policy manager. Also check the video is set to <b>Public or Unlisted</b>. A promotion made with <b>Promote</b> in YouTube Studio that says <b>Active (Limited)</b> or Disapproved has the same kind of cause, a Google Ads policy issue: hover over the status to see it.",
  published="2026-12-14", modified="2026-12-29", date_label="29 Dec 2026",
  body=f'''<h2>Why a video ad gets stuck before it reaches anyone</h2>
<p>Every YouTube ad you run through Google Ads is reviewed before it can serve. Google’s page <a href="{ADREVIEW}" rel="noopener">About the ad review process</a> says the review covers your headline, description, keywords, destination, and any images and video, and starts automatically when you create or edit an ad. Most ads are reviewed within one business day, though some take longer when they need a more complex review.</p>
<p>That review is the reason a campaign can look “live” while nothing is happening. Before you spend time on targeting or budgets, it’s worth knowing what each status means and what to do about it.</p>
<h2>What each ad status means</h2>
<p>Google’s <a href="{ADSTATUS}" rel="noopener">Find your ad status</a> page lists the statuses you’ll see in the Status column. The ones that matter for a video ad:</p>
<ul>
<li><b>Under review:</b> the ad is still being checked and isn’t showing yet.</li>
<li><b>Eligible:</b> the ad complies with policy and can show to all audiences.</li>
<li><b>Eligible (limited):</b> the ad can run, but not in every situation, because of a policy restriction such as trademark use or gambling-related content.</li>
<li><b>Eligible (limited all locations):</b> the policy restriction combined with your targeting means the ad can’t run in the locations you chose.</li>
<li><b>Disapproved:</b> the content or destination breaks a Google Ads policy, so the ad gets no impressions.</li>
<li><b>Not eligible:</b> not a policy problem. The campaign or ad group is paused, removed, ended, pending or incomplete.</li>
</ul>
<p>To see the reason, hover over the status, or add the <b>Policy details</b> column (Columns, then Attributes, then Policy details). That column explains why an ad isn’t Eligible and names the policy involved.</p>
<h2>Promotion says “Active (Limited)”, “Pending” or “Disapproved” in YouTube Studio</h2>
<p>If you promoted the video with <b>Promote</b> (Content, then the Promotions tab in YouTube Studio) rather than in Google Ads, the labels are slightly different. YouTube’s page <a href="https://support.google.com/youtube/answer/16869853" rel="noopener">Troubleshoot issues with Promote</a> explains them:</p>
<ul>
<li><b>Pending, with no budget spent:</b> the promotion is still in the automatic ad review. YouTube says this can take up to 1 to 2 days.</li>
<li><b>Active (Limited) or Disapproved:</b> the review found a Google Ads policy violation in the video, the headline or the description. Hover over the status to see the specific violation.</li>
<li><b>Active for 3 or more days with no activity:</b> YouTube suggests contacting Google Ads support.</li>
</ul>
<p>To fix a limited or disapproved promotion, YouTube gives two options: switch to a different video, or change whatever broke the policy and relaunch the promotion so it is reviewed again. Before you relaunch, check the basics from YouTube’s <a href="https://support.google.com/youtube/answer/16869935" rel="noopener">create and manage promotions</a> page: the video must be <b>public or unlisted</b>, at least <b>10 seconds</b> long, and meet Google’s editorial policy, video ad requirements and YouTube ad requirements. Punctuation, symbols and capitalisation are listed among the editorial policies for Promote, so an all-caps or symbol-heavy headline is worth rewriting.</p>
<p>A promotion that is approved but spends little is a different problem. YouTube says very narrow targeting or a low budget can make a promotion serve slowly or not at all; its suggested fix is to broaden the audience slightly or raise the budget on the promotion’s details page. The rest of this guide covers the same statuses inside Google Ads.</p>
<h2>The content rules that most often hit video ads</h2>
<p>YouTube ads have their own extra standard on top of the general Google Ads policies. The <a href="{ADREQ}" rel="noopener">YouTube and Discover feed ad requirements</a> group it into a few areas. For creators and musicians, these are the ones to check before you promote:</p>
<ul>
<li><b>Exaggerated or inaccurate claims.</b> Clickbait-style promises, misleading claims about price or results, false urgency, or exaggerated health claims. “This will change your life overnight” in the first seconds is the kind of line to rethink.</li>
<li><b>Shocking or negative imagery.</b> Content designed to shock or scare, gore, and graphic footage of accidents or disasters. Content presented neutrally is allowed.</li>
<li><b>Improper content.</b> Graphic violence or dangerous challenges, sexually suggestive content, recreational drugs (including nicotine and cannabis), and profanity or slurs. The page notes that bleeping or censoring is often not enough.</li>
<li><b>Professional media.</b> Trailers for films, TV and games follow a modified standard but must clearly identify the source media.</li>
</ul>
<p>Music videos are where this comes up most. A video can be fine to publish on YouTube and still be limited or disapproved as an <i>ad</i> because of explicit lyrics, suggestive scenes or weapons. If that’s your situation, a clean edit, or a Short cut from the cleanest part, is often the practical route.</p>
<h2>Check the video’s settings, too</h2>
<p>The same requirements page says the video’s visibility must be set to <b>Public</b> or <b>Unlisted</b>. A private or deleted video can’t be used. It also notes that if you change the source video on YouTube, you need to create a new ad with the updated URL, so finish your edits before launching.</p>
<h2>How to fix a disapproved ad</h2>
<p>Google’s <a href="{ADFIX}" rel="noopener">Fix a disapproved ad or appeal a policy decision</a> page gives the steps:</p>
<ol>
<li>Go to <b>Ads</b> in the Campaigns menu and find the disapproved ad.</li>
<li>Hover over the status and select <b>Read the policy</b> to see what was flagged.</li>
<li>Hover over the ad, select <b>Edit</b>, and change it so it complies.</li>
<li>Select <b>Save</b>. The ad is reviewed again automatically.</li>
</ol>
<p>If the problem is the landing page (for example a link in a call-to-action), fix that page or point the ad to one that meets the destination requirements, then save.</p>
<h2>When to appeal instead</h2>
<p>If you’ve fixed the issue or think the decision was a mistake, you can appeal from <b>Tools → Troubleshooting → Policy manager</b>, or by selecting the ads and choosing <b>Appeal policy decision</b>. You pick “Dispute decision” or “Made changes to comply with policy”. Google’s page says each ad has <b>3 appeals</b>, and you should wait at least 24 hours between appeals on the same ads. If an appeal fails or comes back as a duplicate, don’t keep resubmitting; make a minor edit to the ad text or final URL and save it instead.</p>
<h2>How long should you wait?</h2>
<p>Most reviews finish within one business day. The review process page says to check the ad’s status if it has been under review for more than 2 full business days, and to contact Google Ads support if it’s been more than a week. Keep in mind that every change restarts the review, so batch your edits rather than saving one tweak at a time.</p>
<h2>Want someone to handle it?</h2>
<p>Before you spend, run through our <a href="/blog/youtube-ads-campaign-checklist.html">YouTube ads campaign checklist</a>, and if you’re unsure whether to use YouTube’s own tool or a full campaign, read <a href="/blog/youtube-promote-vs-google-ads.html">YouTube Promote vs Google Ads</a>. If you’d rather hand it over, I can <a href="/services/google-ads-for-youtube.html">set up Google Ads for your YouTube videos</a> in your own account, or run <a href="/services/youtube-video-promotion.html">YouTube video promotion</a> for you with ad spend included. Either way, the video still has to meet Google’s ad policies; no one can push a disapproved video through.</p>''',
  faq=[("Why does my YouTube ad say “Eligible (limited)”?", "Google Ads Help says the ad can run, but not in every situation, because of a policy restriction such as trademark use or gambling-related content. Hover over the status or open the Policy details column to see which policy applies."),
       ("What does Active (Limited) mean on a YouTube promotion?", "YouTube Help says a promotion with an Active (Limited) or Disapproved status had a Google Ads policy violation found in its video, headline or description. Hover over the status to see which one, then switch the video or fix the issue and relaunch the promotion for review."),
       ("How long does Google take to review a YouTube ad?", "Google’s ad review page says most ads are reviewed within one business day. If it’s under review for more than 2 full business days, check the status; after more than a week, contact Google Ads support."),
       ("Can I advertise an unlisted YouTube video?", "Yes. Google’s YouTube ad requirements say the video’s visibility must be set to Public or Unlisted. Private videos can’t be used for ads.")],
  cta=("Want your video ad set up the right way?", "I set up and manage YouTube video campaigns in your own Google Ads account: targeting, bidding and optimisation. You pay your ad budget directly to Google.", "set-up-google-ads-for-your-youtube-videos", "See packages on Fiverr")),
 dict(gig="youtube-ads", path="/blog/youtube-chapters-end-screens-after-ads.html", short="Chapters and end screens for paid viewers",
  title="YouTube Chapters, End Screens and Cards: Keep Paid Viewers Watching",
  h1="How to use chapters, end screens and cards so viewers from ads keep watching",
  desc="Before you promote a YouTube video, set up chapters, an end screen and info cards so paid viewers find the part they want and move on to your next video. Steps and limits from YouTube Help.",
  answer="<b>Short answer:</b> ads bring a viewer to one video; <b>chapters</b>, <b>info cards</b> and an <b>end screen</b> decide whether they stay for more. Add at least three timestamps starting at 00:00 to the description for chapters, place up to 5 cards at the moments a related video fits, and put a subscribe element plus one “next video” or playlist in the last 5–20 seconds. Do it before the campaign starts so every paid view gets the same path.",
  published="2026-12-13", modified="2026-12-13", date_label="13 Dec 2026",
  body=f'''<h2>Why this matters when you pay for views</h2>
<p>A promotion campaign is good at one thing: putting a video in front of new people who are likely to care. What happens after that first video is up to your channel. If the viewer can’t find the part they came for, they leave. If the video ends on a black screen, they go back to whatever they were doing. Chapters, info cards and end screens are free tools in YouTube Studio that give each paid viewer a next step, so the money you spend reaches past a single view. They pair well with a strong <a href="/blog/youtube-thumbnail-and-hook-before-ads.html">thumbnail and opening hook</a> and a <a href="/blog/youtube-video-title-for-search.html">searchable title</a>.</p>
<h2>Chapters: let people jump to what they came for</h2>
<p>YouTube’s help page on <a href="{CHAPTERS}" rel="noopener">video chapters</a> describes them as sections of a video, each with its own preview, that let viewers rewatch or skip to different parts. To add your own, open the video in YouTube Studio and list timestamps and titles in the description. The rules are short:</p>
<ul>
<li>The first timestamp must be <b>00:00</b>.</li>
<li>You need <b>at least three</b> timestamps, in ascending order.</li>
<li>Each chapter must be <b>at least 10 seconds</b> long.</li>
</ul>
<p>Your own timestamps override YouTube’s automatic chapters, which are switched on by default for new uploads but aren’t available for every video. If you don’t have chapters yet, the help page says you may need access to advanced features, and that chapters aren’t available on channels with active strikes or on content that may be inappropriate for some viewers.</p>
<p>Chapters suit longer videos best: tutorials, reviews, podcasts and interviews. Name each chapter with words people would search for (“Setting up the campaign”, “Results after 7 days”), not “Part 2”. For a podcast episode, a chapter per guest question makes a long video far easier to sample, which is why we recommend it in our guide to <a href="/blog/grow-video-podcast-on-youtube.html">growing a video podcast on YouTube</a>.</p>
<h2>Info cards: point to the next video at the right moment</h2>
<p>According to YouTube Help on <a href="{CARDS}" rel="noopener">info cards</a>, you can add <b>up to 5 cards</b> to one video, and each card can feature a video, a playlist, a channel or, for channels in the YouTube Partner Program, an external link. You choose when each card appears.</p>
<p>Use cards where a viewer would naturally want more: “I explain this step in detail here”, a related song, or part two of a series. One well-timed card is better than five in the first minute. Two limits to keep in mind: cards aren’t available on videos set as made for kids, and the help page says the system may choose which teasers and cards to show based on performance, viewer behaviour and device.</p>
<h2>End screens: turn the last seconds into the next view</h2>
<p>YouTube’s page on <a href="{ENDSCREEN}" rel="noopener">adding end screens</a> sets out how they work:</p>
<ul>
<li>An end screen can cover the <b>last 5–20 seconds</b> of a video, and the video has to be <b>at least 25 seconds</b> long.</li>
<li>A standard 16:9 video can show <b>up to four elements</b>: a video (your latest upload, “best for viewer” or a specific one), a playlist, a subscribe button, another channel, or a link if you’re in the Partner Program.</li>
<li>End screens aren’t available on videos set as made for kids, in the YouTube Music app, on mobile web or on 360 videos, and viewers can hide them.</li>
</ul>
<p>Plan for the end screen while editing. Leave 5–20 seconds at the end with something worth watching (a short outro, the chorus fading out, a one-line pitch for the next episode) and keep important visuals out of the area the elements will cover. For a viewer who arrived from an ad, the most useful pair is usually <b>subscribe</b> plus <b>one specific next video or playlist</b> on the same topic, so they have one clear choice.</p>
<h2>A quick setup by video type</h2>
<ul>
<li><b>Music video:</b> no chapters needed for a single song. End screen: subscribe plus a playlist of your other releases. If it’s part of a launch, see our guide to <a href="/blog/youtube-premiere-music-video-release.html">premiering a music video</a>.</li>
<li><b>Tutorial or review:</b> chapters for each step; a card at the point you mention a related video; end screen with the next tutorial in the series.</li>
<li><b>Podcast or interview:</b> chapters per topic; end screen with the latest episode and subscribe.</li>
<li><b>Shorts:</b> these tools are made for regular videos, so for Shorts focus on the hook and a related long video instead.</li>
</ul>
<h2>Check whether it’s working</h2>
<p>Once the campaign runs, open YouTube Analytics. The end screens help page points to end screen metrics in the expanded reports, and our guide on <a href="/blog/youtube-ad-views-in-analytics.html">how ad views show in YouTube Analytics</a> explains where advertising traffic appears. If paid viewers watch but rarely click the end screen, try a more closely related video in that slot before changing anything else. And skip shortcuts: views from bots or exchanges don’t click anything and break YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a>.</p>
<h2>Ready to promote?</h2>
<p>With chapters, cards and an end screen in place, my <a href="/services/youtube-video-promotion.html">YouTube video promotion</a> runs real Google Ads to viewers interested in your niche, with ad spend included. Promoting a series? See <a href="/services/promote-multiple-youtube-videos.html">promote multiple YouTube videos</a>, or <a href="/services/youtube-podcast-promotion.html">podcast promotion</a> for episodes.</p>''',
  faq=[("How many chapters does a YouTube video need?", "At least three. YouTube Help says the first timestamp must be 00:00, timestamps must be in ascending order, and each chapter must be at least 10 seconds long."),
       ("Why is my end screen option greyed out?", "YouTube Help says a video must be at least 25 seconds long to have an end screen, and end screens aren’t available on videos set as made for kids or on 360 videos."),
       ("Can I add an external link in an end screen or card?", "Only if your channel is in the YouTube Partner Program, and the linked site must follow YouTube’s policies. Otherwise you can link to videos, playlists, channels and the subscribe button.")],
  cta=("Set up for the next view? Now bring in the first one.", "I run real Google Ads campaigns for your video, with ad spend included. Views show up in YouTube Studio as advertising.", "do-top-youtube-channel-promotion", "See packages on Fiverr")),
 dict(gig="youtube-ads", path="/blog/youtube-video-title-for-search.html", short="Write a searchable video title",
  title="How to Write a YouTube Title for Search Before You Promote the Video",
  h1="How to write a YouTube video title people search for, before you pay to promote it",
  desc="A practical guide to YouTube titles and descriptions before you run ads: searchable vs intriguing titles, front-loading the key words, what YouTube Help says about descriptions and tags, and how to check the words viewers really use.",
  answer="<b>Short answer:</b> pick the one or two words people would actually type to find your video, put them near the <b>start of a short, accurate title</b>, and repeat them naturally in the <b>first lines of the description</b>. YouTube Help says viewers may only see part of a title and that tags play only a minimal role in discovery. Fix the title before you promote, because every paid viewer who later searches for you, or sees the video suggested, meets the same words.",
  published="2026-12-11", modified="2026-12-11", date_label="11 Dec 2026",
  body=f'''<h2>Why the title matters even when you pay for ads</h2>
<p>A promotion campaign brings new people to your video, but the title keeps working long after the ads stop. It is what shows in search results, in Suggested videos next to other people’s content, and on the watch page itself. If paid viewers like the video and later look for it again, or for more like it, a clear title is how they find it. And in in-feed placements, your title and thumbnail are the ad. That’s why this guide pairs with our <a href="/blog/youtube-thumbnail-and-hook-before-ads.html">thumbnail and hook checklist</a>: get both right first, then spend.</p>
<h2>Searchable or intriguing: choose who the title is for</h2>
<p>YouTube’s own <a href="{TITLETIPS}" rel="noopener">thumbnail and title tips</a> describe two kinds of title. A <b>searchable</b> title says plainly what to expect and is aimed at people already looking for that topic, such as “How to play G, C and D chords on guitar for beginners”. An <b>intriguing</b> title sparks curiosity for people who weren’t searching, which suits Home and Suggested. YouTube suggests choosing based on who your audience is and where they’ll find the video.</p>
<p>For promotion this choice is practical. Tutorials, reviews, podcasts on a clear topic and “how to” content usually do better with searchable titles, because the people you reach with ads can come back through search. A music video is different: fans search the artist and song name, so “Artist – Song (Official Music Video)” is the searchable title, and anything clever belongs in the thumbnail.</p>
<h2>A five-step title check before you promote</h2>
<ol>
<li><b>Find the words people use.</b> Ask what you would type to find this video. YouTube Help recommends the Research tab in YouTube Analytics and Google Ads Keyword Planner for popular terms and synonyms, and the “how viewers find” report for the search terms viewers already use on your channel.</li>
<li><b>Put the important words first.</b> YouTube Help notes that viewers may only see part of your title, so keep it short and put the key words near the beginning. Episode numbers, series names and channel branding go at the end.</li>
<li><b>Be accurate.</b> YouTube asks for titles that accurately represent the video. A title that over-promises wins the click and loses the viewer, and with ads you pay for that click.</li>
<li><b>Go easy on caps and emoji.</b> The same help page suggests limiting ALL CAPS and emoji and using them only to emphasise a feeling or something special.</li>
<li><b>Read it next to the thumbnail.</b> The two are seen together. They should add to each other, not repeat the same words.</li>
</ol>
<h2>The description: where the keywords really go</h2>
<p>YouTube’s <a href="{DESCTIPS}" rel="noopener">tips for video descriptions</a> say descriptions help both viewers and the system understand what the video is about, and recommend using your one or two main words in both the title and the description. The first few lines are what people see before “Show more”, so describe the video there instead of starting with links. Each video should get its own description; the limit is 5,000 characters. Chapters, credits and links to related playlists can go below.</p>
<h2>Tags: a small job</h2>
<p>According to YouTube’s help page on <a href="{TAGSHELP}" rel="noopener">adding tags</a>, the title, thumbnail and description are more important for discovery, and tags play only a minimal role. They are mainly useful if your topic or name is often misspelled. The same page warns that adding excessive tags to the description breaks YouTube’s spam and deceptive-practices policies, so don’t paste long keyword lists.</p>
<h2>Promoting in the US, UK or Canada?</h2>
<p>If you target English-speaking countries, write the title in the words people there use: “soccer” or “football”, “color” or “colour”, “apartment” or “flat”. If you also want viewers in another language, for example French-speaking Canada, YouTube lets you <a href="{TITLETRANS}" rel="noopener">translate your title and description</a> in YouTube Studio, so viewers can see them in their own language. Our guides to <a href="/blog/get-us-viewers-on-youtube.html">getting US viewers</a> and <a href="/blog/youtube-promotion-canada-artists-creators.html">promotion in Canada</a> cover the targeting side.</p>
<h2>After the campaign starts</h2>
<p>Keep the title stable while ads run so you can read the results. If you want to test alternatives, YouTube’s Test &amp; compare feature (covered in the thumbnail guide) is the safer way to do it. Then check how paid viewers behave in YouTube Studio, as explained in <a href="/blog/youtube-ad-views-in-analytics.html">how ad views show in YouTube Analytics</a>. Avoid anything that inflates numbers artificially: bought views break YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a>.</p>
<h2>Ready to promote?</h2>
<p>Once the title, thumbnail and description are ready, my <a href="/services/youtube-video-promotion.html">YouTube video promotion</a> runs real Google Ads to viewers interested in your niche, with ad spend included. For songs, see <a href="/services/music-video-promotion.html">music video promotion</a>, and for a US audience, <a href="/services/usa-youtube-promotion.html">USA YouTube promotion</a>.</p>''',
  faq=[("Do YouTube tags still help a video rank?", "Only a little. YouTube Help says tags play a minimal role in discovery and are mainly useful when your content is often misspelled. The title, thumbnail and description matter more."),
       ("How long should a YouTube title be?", "Short enough that the key words show. YouTube Help says viewers may only see part of a title, so put the most important words near the beginning and leave episode numbers or branding for the end."),
       ("Should I change my title while running ads?", "Try not to. Changing it mid-campaign makes results hard to compare. Settle the title first, or use YouTube’s Test & compare feature if your channel has it.")],
  cta=("Title ready? Put the video in front of the right viewers.", "I run real Google Ads campaigns for your video, with ad spend included. Views show up in YouTube Studio as advertising.", "do-top-youtube-channel-promotion", "See packages on Fiverr")),
 dict(gig="youtube-ads", path="/blog/youtube-thumbnail-and-hook-before-ads.html", short="Thumbnail and hook before ads",
  title="Fix Your Thumbnail and Hook Before Paying for YouTube Ads",
  h1="How to choose a thumbnail and opening hook before you pay for YouTube ads",
  desc="Before you promote a YouTube video with Google Ads, check the two things ads can’t fix: the thumbnail people see in feeds and the first seconds they see in in-stream ads. A practical checklist using YouTube’s Test & compare and Google’s creative guidance.",
  answer="<b>Short answer:</b> ads buy attention, but your <b>thumbnail</b> decides whether people click an in-feed ad and your <b>first five seconds</b> decide whether they skip an in-stream ad. Before spending, make the thumbnail readable at small size and honest about the video, open with the payoff rather than a slow intro, and if your channel has access, run YouTube’s <b>Test &amp; compare</b> on up to 3 thumbnails or titles first.",
  published="2026-12-10", modified="2026-12-10", date_label="10 Dec 2026",
  body=f'''<h2>Why the creative matters more than the budget</h2>
<p>A promotion campaign can put your video in front of the right people, but it can’t make them watch. On YouTube there are two moments where you win or lose a viewer. In an <b>in-feed</b> ad, your video appears among search results and recommendations, so the thumbnail and title are doing the selling. In a <b>skippable in-stream</b> ad, the video plays before or during another video and the viewer can skip it after a few seconds, so the opening is everything. Fixing these two things before you spend is the cheapest improvement you can make. Our guide to <a href="/blog/youtube-ad-formats-for-music-videos.html">YouTube ad formats</a> explains how the placements differ.</p>
<h2>Thumbnail checklist</h2>
<ul>
<li><b>Readable at phone size.</b> Most people see your thumbnail small. One clear subject, high contrast and no more than a few words usually beats a busy collage.</li>
<li><b>Honest.</b> The image should match what happens in the video. A thumbnail that promises something the video doesn’t deliver may win the click and lose the viewer seconds later, which wastes ad budget.</li>
<li><b>Correct size.</b> YouTube’s help page <a href="{THUMBS}" rel="noopener">Add custom thumbnails</a> asks for a 16:9 image for regular videos in a format such as JPG or PNG, with a minimum width of 640 pixels. Upload a large, sharp file so it holds up on TV screens too.</li>
<li><b>Allowed.</b> Custom thumbnails need a verified account, and YouTube says thumbnails must follow its Community Guidelines. A thumbnail that breaks them can be removed and lead to a strike, so skip anything shocking or misleading.</li>
</ul>
<h2>Test before you promote: YouTube’s Test &amp; compare</h2>
<p>If your channel has advanced features, YouTube Studio on a computer lets you <a href="{ABTEST}" rel="noopener">A/B test titles and thumbnails</a>. According to YouTube Help you can test up to 3 thumbnails, 3 titles, or combinations of both. YouTube picks the winner by <b>watch time</b>, not click-through rate, which is the right goal: a thumbnail that brings people who stay is worth more than one that just gets clicks. Tests can take a few days or up to two weeks, and can end as “Performed Same” or “Inconclusive”.</p>
<p>A few limits from the same page: the test isn’t available for Shorts, Premieres before they end, or videos that are made for kids, private, or set for mature audiences, and changing the title or thumbnail while it runs stops the test. If you’re launching a music video or another release where timing matters, run the test in the first days and switch on ads once you have a winner.</p>
<h2>Hook checklist: the first five seconds</h2>
<p>Google’s <a href="{CREATIVE}" rel="noopener">creative guidance for YouTube ads</a> puts “capture viewer attention in the first 5 seconds” first. It recommends high-energy visuals and a curiosity-driven start, and warns against static text over generic footage. It also suggests a clear voice-over, since most people watch YouTube with sound on, and stating the benefit early. For a creator video, that translates to:</p>
<ol>
<li><b>Start with the payoff.</b> Show the result, the best moment or the question your video answers in the first lines. Move the logo sting, channel intro and “hey guys” to later, or cut them.</li>
<li><b>Say who it’s for.</b> “If you’re learning guitar chords…” tells the right viewer to stay and the wrong one to skip, which also keeps your paid views relevant.</li>
<li><b>For music, open on the song.</b> Start with the hook or chorus rather than a long silent intro. If your official video has a long intro, consider promoting a cut that starts with the music.</li>
<li><b>Match the thumbnail.</b> The first frames should deliver what the thumbnail promised, so in-feed clickers don’t leave straight away.</li>
</ol>
<h2>How to tell if the hook works once ads are running</h2>
<p>After the campaign starts, look at view rate in Google Ads and at audience retention for the advertising traffic in YouTube Studio. A big drop in the first seconds points to the opening; a low click-through in feeds points to the thumbnail. Our guide on <a href="/blog/youtube-ad-views-in-analytics.html">how ad views show in YouTube Analytics</a> explains where to find each number. Change one thing at a time so you know what made the difference.</p>
<h2>What not to do</h2>
<p>Don’t try to “fix” weak creative by buying views from bots or exchanges. Those views don’t watch, they break YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a>, and they muddy the data you need to improve the video. Real ads with a strong thumbnail and hook are slower but give you numbers you can trust.</p>
<h2>Want help with the ads part?</h2>
<p>When your thumbnail and opening are ready, my <a href="/services/youtube-video-promotion.html">YouTube video promotion</a> runs Google Ads to viewers in your niche, with ad spend included. For vertical clips, see <a href="/services/youtube-shorts-promotion.html">YouTube Shorts promotion</a>. If you’re still deciding how much to spend, read <a href="/blog/youtube-promotion-cost.html">what YouTube promotion costs</a>.</p>''',
  faq=[("Does the thumbnail matter for in-stream ads?", "Less than for in-feed ads. In a skippable in-stream ad the video starts playing, so the first seconds matter most. In in-feed placements people see a thumbnail and text first, so the thumbnail decides whether they click."),
       ("How does YouTube choose the winner in Test & compare?", "YouTube Help says the winning title or thumbnail is the one with the highest watch time, not the highest click-through rate. If there is no clear winner, the first one you uploaded is shown."),
       ("Can I A/B test a Shorts thumbnail?", "No. YouTube’s Test & compare feature isn’t available for Shorts, and also not for videos made for kids, private videos or Premieres until they end.")],
  cta=("Ready to put your video in front of the right viewers?", "I run real Google Ads campaigns for your video, with ad spend included. Views show up in YouTube Studio as advertising.", "do-top-youtube-channel-promotion", "See packages on Fiverr")),
 dict(gig="music", path="/blog/target-youtube-ads-fans-of-similar-artists.html", short="Target fans of similar artists",
  title="How to Target YouTube Ads at Fans of Similar Artists (Custom Segments and Placements)",
  h1="How to show your YouTube music ad to fans of artists like you",
  desc="How independent artists can aim a Google Ads video campaign at fans of similar artists: custom segments built from artist names, search terms and websites, affinity and in-market segments, and channel placements, with what Google Help says about each.",
  answer="<b>Short answer:</b> in a Google Ads video campaign, build a <b>custom segment</b> from the names of artists, songs and scenes your fans already follow, plus the music sites they visit, and add it to your ad group. Because the campaign runs on YouTube, Google says the “searched for any of these terms” option uses real Google and YouTube searches. Add a few <b>placements</b> (specific channels or videos in your genre) in a separate ad group, and compare the two by view rate and subscribers, not raw views.",
  published="2026-12-09", modified="2026-12-09", date_label="9 Dec 2026",
  body=f'''<h2>Why “fans of similar artists” beats “music lovers”</h2>
<p>Most people who like music are not going to like your song. A broad interest such as “music lovers” reaches a huge, mixed audience, and you pay to show a drill track to someone who only listens to country. The people most likely to stay past the first five seconds are the ones already listening to artists close to your sound. Google Ads doesn’t offer a ready-made “fans of artist X” list, but it gives you two tools that get close: custom segments and placements.</p>
<h2>Option 1: a custom segment built from your scene</h2>
<p>Google’s help page <a href="{CUSTOMSEG}" rel="noopener">About custom segments</a> says custom segments let you reach your ideal audience “by entering relevant keywords, URLs, and apps”, and that they work in Video campaigns as well as Display, Gmail and Demand Gen. There are three kinds of input:</p>
<ul>
<li><b>Interests or behaviours (keywords).</b> Phrases that describe your listener. For a musician that usually means similar artists, their best-known songs, your sub-genre (“bedroom pop”, “UK garage”), and the scene around it.</li>
<li><b>People who searched for these terms on Google.</b> Google says this option applies on Google properties such as Google.com and YouTube, which is exactly where a YouTube campaign runs. On other campaign types the same terms are used as interests instead.</li>
<li><b>Websites and apps.</b> Enter the music blogs, playlist sites and apps your fans use. Google is clear that this reaches people who browse <i>similar</i> sites; it “doesn’t mean your ads will show on those URLs.”</li>
</ul>
<p>Google’s system then interprets all of these signals and builds the audience, and it reviews what you enter against its advertising policies. In practice I keep each custom segment tight: 10 to 20 terms that really belong together. A list that mixes three genres produces an audience that matches none of them.</p>
<h3>How to set it up</h3>
<ol>
<li>In Google Ads, open your video campaign and go to the ad group’s audience settings.</li>
<li>Choose to create a new custom segment and name it after the scene (for example “Alt-R&amp;B similar artists”).</li>
<li>Add your artist names, song titles and genre phrases. If the campaign runs only on YouTube, use the “searched for any of these terms” option for the strongest signal.</li>
<li>Optionally add a few music sites under “people who browse websites similar to”.</li>
<li>Save, and keep your location settings as they are. Google’s <a href="{VIDTARGET}" rel="noopener">video targeting page</a> says location targeting works as an intersection, so a UK-only campaign still shows only in the UK.</li>
</ol>
<h2>Option 2: affinity and in-market segments</h2>
<p>Google’s page <a href="{SEGMENTS}" rel="noopener">About audience segments</a> describes <b>affinity</b> segments as reaching people “based on what they’re passionate about and their habits and interests”, and <b>in-market</b> segments as people actively researching a product or service. For music, the relevant affinity categories are broad genre fans. They are useful as a comparison or for a very large release, but on a small budget a custom segment built from your own scene is usually more focused.</p>
<h2>Option 3: placements on channels in your genre</h2>
<p>Placements let you target specific YouTube channels and videos instead of people. Google’s video targeting page notes that combining several <i>content</i> methods (placements, topics, keywords) means your ads can show on <i>any</i> of the selected content, which widens reach rather than narrowing it. Keep placements in their own ad group so you can see what they do.</p>
<p>Two cautions. First, Google says that if you target or exclude certain YouTube music artist channels, you have to check which videos are included, so review the list before launch. Second, a big artist’s official channel may have little room for your ad and plenty of competition. Smaller channels in your niche, such as genre playlists, live-session channels and reviewers, often make better placements.</p>
<h2>How to judge which targeting works</h2>
<ul>
<li><b>View rate.</b> Of the people who saw the ad, how many watched it? A higher view rate means the audience fits the song.</li>
<li><b>Average view duration on the video.</b> In YouTube Studio, check the advertising traffic row. Our guide to <a href="/blog/youtube-ad-views-in-analytics.html">how ad views show in YouTube Analytics</a> explains where to look.</li>
<li><b>Subscribers and returning viewers.</b> These show whether the ad found fans, not just viewers.</li>
</ul>
<p>Give each ad group a fair run before judging, then move budget to the one that keeps people watching. Ad format matters too: see <a href="/blog/youtube-ad-formats-for-music-videos.html">which YouTube ad format suits a new music video</a>.</p>
<h2>What to avoid</h2>
<p>Never use another artist’s name in your ad text or title to pretend a connection, and don’t buy “fan” traffic from view sellers. Targeting an audience is normal advertising; artificial views break YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a>.</p>
<h2>Want it done for you?</h2>
<p>My <a href="/services/music-video-promotion.html">music video promotion</a> runs Google Ads in-stream and in-feed campaigns aimed at music fans, with ad spend included. If you prefer to keep the campaign in your own account with custom segments you control, I can <a href="/services/google-ads-for-youtube.html">set up Google Ads for your YouTube videos</a>.</p>''',
  faq=[("Can I target fans of a specific artist on YouTube?", "Not by picking a ready-made fan list. You can get close by adding that artist’s name, songs and genre terms to a custom segment, and by targeting videos or channels in the same genre as placements. Google decides the final audience from those signals."),
       ("Does a custom segment with website URLs show my ad on those websites?", "No. Google Help says the URL option reaches people who browse websites similar to the ones you enter, and that it doesn’t mean your ads will show on those URLs."),
       ("Should I combine custom segments and placements in one ad group?", "It is easier to learn from them separately. Put audiences in one ad group and placements in another, then compare view rate, watch time and subscribers before shifting budget.")],
  cta=("Want your song in front of fans of artists like you?", "I run Google Ads campaigns for music videos aimed at people with matching music interests, with ad spend included.", "do-mega-youtube-video-promotion-to-music-lovers", "See packages on Fiverr")),
 dict(gig="music", path="/blog/youtube-premiere-music-video-release.html", short="YouTube Premieres for a music release",
  title="YouTube Premiere for a Music Video: Setup, Trailers and When to Run Ads",
  h1="How to use a YouTube Premiere for a new music video (and when to start ads)",
  desc="How to set up a YouTube Premiere for a music video release in YouTube Studio, what fans see before and during it, trailer rules, how ads work during a Premiere, and when to start paid promotion.",
  answer="<b>Short answer:</b> upload the music video in YouTube Studio, choose <b>Schedule</b>, tick <b>Set as Premiere</b>, then use <b>Set up Premiere</b> to pick a countdown theme and length. YouTube’s own release guide suggests premiering the official video on the same day the song comes out. The Premiere gives fans a shared watch party; paid ads are best started once it ends and the video is a normal upload, so the people you pay to reach land on the full video rather than a waiting screen.",
  published="2026-12-08", modified="2026-12-08", date_label="8 Dec 2026",
  body=f'''<h2>What a Premiere actually is</h2>
<p>A Premiere lets you schedule a new upload so that you and your fans watch it for the first time together, with live chat running alongside. According to YouTube Help (<a href="{PREMIERE}" rel="noopener">Premiere a new video</a>), a public watch page exists before the start time. People can share it, set a reminder, comment and chat, and Premieres can show up in search, on the Home page and in recommendations. Viewers who set a reminder are notified about 30 minutes before and again when it starts.</p>
<p>When the scheduled time arrives, the countdown plays, then the video runs like a live broadcast: viewers can rewind but can’t skip ahead of what has already played. When it ends, the video stays on your channel as a regular upload, the chat replay remains available, and the views from the Premiere count toward the video.</p>
<h2>How to set up a Premiere in YouTube Studio</h2>
<ol>
<li>In YouTube Studio, click <b>Create</b>, then <b>Upload videos</b>, and fill in the title, description, thumbnail and tags as normal.</li>
<li>On the visibility step, choose <b>Schedule</b>, pick the date and time, and tick <b>Set as Premiere</b>. (For an instant Premiere, choose Public and <b>Set as instant Premiere</b>; it starts once processing finishes.)</li>
<li>Click <b>Set up Premiere</b> to choose a countdown theme and countdown length, then click <b>Schedule</b>.</li>
</ol>
<p>On a phone, the YouTube app offers <b>Set as Premiere</b> on the Set visibility screen when you upload. Two limits matter for music: Shorts can’t be premiered, and YouTube doesn’t support Premieres for 360 or VR180 video or output above 1080p. If your video is mastered in 4K, check the upload settings before you plan a Premiere around it.</p>
<h2>Countdown, trailer and Live Redirect</h2>
<p>YouTube’s page on <a href="{PREMIERE_CUSTOM}" rel="noopener">customizing your Premiere</a> explains the extras. Two minutes before the start, viewers see a live countdown video in the theme you chose. Channels with more than 1,000 subscribers and no Community Guidelines strikes can add a <b>trailer</b> of 15 seconds to 3 minutes that plays on the watch page before the Premiere. Upload the trailer as a normal video first, then add it under Set up Premiere. A 30-second cut of the chorus works well here.</p>
<p>YouTube’s <a href="{RELEASE}" rel="noopener">Release Strategy on YouTube</a> guide also suggests going live right before or right after the Premiere and using Live Redirect to move viewers from the stream into the Premiere (or the other way round). For an artist, a short live Q&amp;A before the countdown gives fans a reason to arrive early.</p>
<h2>When to premiere a music video</h2>
<p>The same release guide is direct about timing: premiere your official music video on the same day the song or album is released. If the video isn’t ready on release day, line the Premiere up with another high-impact moment instead, such as a tour announcement. Pick a start time that suits where most of your fans live. If your audience is spread across the US, UK and Canada, a slot in the US afternoon is early evening in London, though only your own Analytics can tell you where your listeners actually are.</p>
<p>The guide also connects Premieres to Shorts: upload an “Out Now” Short on release day using the official audio, and link it to the music video. That Short is separate from the Premiere itself, since Shorts can’t be premiered.</p>
<h2>Ads and the Premiere: what to know</h2>
<p>Two different kinds of ads are involved, and they are easy to mix up.</p>
<ul>
<li><b>Ads shown on your Premiere (earning money).</b> If your channel is eligible for ad revenue, YouTube says pre-roll ads can run during the Premiere, but mid-roll and post-roll ads can’t. Afterwards, your usual upload ad settings apply.</li>
<li><b>Ads promoting your Premiere (spending money).</b> These are video campaigns you run in Google Ads to reach new listeners.</li>
</ul>
<p>For the second kind, my advice is to launch the campaign when the Premiere ends. Someone who has never heard of you and clicks an ad is unlikely to wait through a countdown, but they will watch a finished video and can subscribe straight away. Use the Premiere to gather the fans you already have, then use paid promotion in release week to find new ones. Our guide to <a href="/blog/youtube-ad-formats-for-music-videos.html">YouTube ad formats for music videos</a> covers which format to choose, and <a href="/blog/how-to-promote-music-video-youtube.html">how to promote a music video on YouTube</a> has the full release-week checklist.</p>
<p>Whatever you do, avoid services that sell views or chat activity for a Premiere. Bots and view exchanges break YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a>, and a chat full of strangers posting emojis doesn’t build a fanbase.</p>
<h2>Want help after the Premiere?</h2>
<p>My <a href="/services/music-video-promotion.html">music video promotion</a> runs Google Ads in-stream and in-feed campaigns aimed at people with music interests, with ad spend included, so it fits neatly into release week. If you would rather keep the campaign in your own account, I can <a href="/services/google-ads-for-youtube.html">set up Google Ads for your YouTube videos</a> instead.</p>''',
  faq=[("Can I premiere a YouTube Short?", "No. YouTube Help says Shorts aren’t supported for Premieres. You can still post an “Out Now” Short on release day that links to the premiered music video."),
       ("Do Premiere views count toward my video’s views?", "Yes. YouTube says views from the Premiere carry over to the video, which stays on your channel as a regular upload once the Premiere ends."),
       ("Who can add a trailer to a Premiere?", "According to YouTube Help, channels with more than 1,000 subscribers and no Community Guidelines strikes can add a trailer of 15 seconds to 3 minutes. It plays on the watch page before the Premiere starts.")],
  cta=("Premiering a new music video?", "After the Premiere, I can run Google Ads in-stream and in-feed campaigns aimed at music fans, with ad spend included.", "do-mega-youtube-video-promotion-to-music-lovers", "See packages on Fiverr")),
 dict(gig="music", path="/blog/youtube-ad-formats-for-music-videos.html", short="YouTube ad formats for music videos",
  title="Skippable, Bumper or Shorts Ads: Which YouTube Ad Format for a New Music Video?",
  h1="Skippable, bumper or Shorts ads: which YouTube ad format suits a new music video?",
  desc="A plain-English comparison of skippable in-stream, in-feed, bumper, non-skippable and Shorts ads for promoting a new music video, with how each one is billed and what counts as a view.",
  answer="<b>Short answer:</b> for most new music videos, start with <b>skippable in-stream</b> and <b>in-feed</b> ads, because they can add TrueView views you pay for only when people choose to watch, and you can remarket to those viewers later. Add <b>Shorts ads</b> if you have a vertical clip of the song. Use <b>bumper</b> or <b>non-skippable</b> ads only to remind people who already know the track: Google bills them per impression and they don’t produce TrueView views.",
  published="2026-12-06", modified="2026-12-06", date_label="6 Dec 2026",
  body=f'''<h2>The formats, side by side</h2>
<p>Google’s page <a href="{FORMATS}" rel="noopener">About video ad formats</a> lists six formats you can run from Google Ads: skippable in-stream, in-feed, non-skippable in-stream, bumper, YouTube Shorts and Masthead. Masthead is the big Home-page placement sold on a reservation basis, so it is out of reach for almost every independent release. The other five are the real choices:</p>
<ul>
<li><b>Skippable in-stream</b>: plays before, during or after other videos, and viewers can skip after 5 seconds. Google sets no maximum length (it recommends under 3 minutes).</li>
<li><b>In-feed</b>: a thumbnail and text in YouTube search results, next to related videos, on the mobile Home feed and in the Subscriptions feed. People click to watch, and the video plays on its watch page.</li>
<li><b>Shorts ads</b>: appear between Shorts in the Shorts feed and look like organic Shorts. Viewers can swipe past straight away.</li>
<li><b>Non-skippable in-stream</b>: 15 to 60 seconds depending on the campaign subtype, and nobody can skip.</li>
<li><b>Bumper</b>: non-skippable ads of 5 to 6 seconds.</li>
</ul>
<h2>How each one is billed</h2>
<p>This is where the difference matters most for a music budget. According to Google:</p>
<ul>
<li><b>Skippable in-stream</b> with CPV bidding: you pay when a viewer watches 30 seconds (or the whole ad if it is shorter) or interacts with it, whichever comes first.</li>
<li><b>In-feed</b>: you are charged when someone clicks to watch, or, in a Video view campaign, when they watch it autoplay for at least 10 seconds.</li>
<li><b>Shorts ads</b> with CPV bidding: a TrueView view is counted at 10 seconds watched (or the end of the video, if sooner), a click on the call-to-action, or a like, comment or share. You are charged at most once per impression.</li>
<li><b>Bumper</b> and <b>non-skippable</b>: Target CPM, so you pay for impressions whether or not anyone pays attention.</li>
</ul>
<p>Google’s comparison table also shows that all of these formats can add to your video’s public view count, but only skippable in-stream, in-feed and Shorts ads add TrueView views in Google Ads, and only those three let you remarket to the people who watched. For an artist trying to find new fans, that remarketing list is valuable: it is a group of people who actually chose to watch your song.</p>
<h2>Which format fits which goal</h2>
<p><b>Release week, new audience.</b> Lead with skippable in-stream. Someone who sits through 30 seconds of a song they didn’t pick is a strong signal of a possible fan, and that is exactly the moment you pay. Put the hook or the strongest visual in the first 5 seconds, because that is all you are guaranteed before the skip button appears.</p>
<p><b>People already searching your genre.</b> In-feed ads sit in search results and next to related videos, so they meet viewers who are actively browsing. Your thumbnail and title do the selling here, so test them before you spend: see <a href="/blog/how-to-promote-music-video-youtube.html">how to promote a music video on YouTube</a> for a release checklist.</p>
<p><b>A vertical cut of the song.</b> If you have a 15 to 60 second Short (a chorus, a dance moment, a behind-the-scenes clip), Shorts ads put it in the feed where it looks native. Point the call-to-action to the full video. Our <a href="/services/youtube-shorts-promotion.html">Shorts promotion</a> service does exactly this.</p>
<p><b>Reminding people who already know you.</b> Bumpers and non-skippable ads are useful for a tour date or a release-day reminder to an audience that has already watched. As a first touch for an unknown song, 6 seconds rarely gives a listener enough to decide.</p>
<h2>Common mistakes with music video ads</h2>
<ul>
<li><b>A slow intro.</b> A 20-second cinematic intro works on the watch page but burns budget in a skippable ad. Consider uploading a separate ad cut that starts on the hook.</li>
<li><b>Judging by views alone.</b> Check average view duration and subscribers on the YouTube advertising row in YouTube Studio. Our guide to <a href="/blog/youtube-ad-views-in-analytics.html">how ad views show in Analytics</a> explains why Google Ads and Studio numbers differ.</li>
<li><b>Mixing up ads and bought views.</b> Real ads are allowed; buying views from bots or exchanges breaks YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a>.</li>
</ul>
<h2>Want it set up for you?</h2>
<p>My <a href="/services/music-video-promotion.html">music video promotion</a> uses Google Ads in-stream and in-feed placements aimed at music fans, with ad spend included. If you would rather keep everything in your own account, I can <a href="/services/google-ads-for-youtube.html">set up Google Ads for your YouTube videos</a> and you choose the budget.</p>''',
  faq=[("Which YouTube ad format is cheapest for a new song?", "There is no fixed price for any format, because costs depend on your targeting and competition. What differs is what you pay for: skippable in-stream ads with CPV bidding charge only when someone watches 30 seconds (or the whole ad if shorter) or interacts, while bumper and non-skippable ads are billed per impression."),
       ("Do bumper ads add views to my music video?", "Google says bumper ads can increase your public view count, but they don’t add TrueView views in Google Ads and you can’t remarket to people who saw them."),
       ("Can I run Shorts ads for a music video?", "Yes. Shorts ads appear between Shorts in the Shorts feed. A short vertical clip of the song usually works best, with the call-to-action pointing to the full video.")],
  cta=("Want your new music video in front of music fans?", "I run Google Ads in-stream and in-feed campaigns aimed at people with music interests, with ad spend included.", "do-mega-youtube-video-promotion-to-music-lovers", "See packages on Fiverr")),
 dict(gig="youtube-ads", path="/blog/youtube-ad-views-in-analytics.html", short="YouTube ad views in Analytics",
  title="What Are YouTube Advertising Views in Analytics?",
  h1="What “YouTube advertising” views mean in YouTube Analytics",
  desc="“YouTube advertising” in YouTube Analytics is the traffic source for views from your video ads. Where to find it, how ad views count, and why they differ from Google Ads.",
  answer="<b>Short answer:</b> in YouTube Studio, open Analytics, go to the Content tab and look at Traffic source types. Views from your video ads appear in the row called <b>YouTube advertising</b>. YouTube says the Views on that row match the public views ads add to your watch-page count, while Engaged views on the same row match the billable TrueView views in Google Ads. Traffic source data can take 48 to 72 hours to settle, so check again after a few days before comparing numbers.",
  published="2026-12-05", modified="2026-12-28", date_label="28 Dec 2026",
  body=f'''<h2>Where to find ad views in YouTube Studio</h2>
<p>Open YouTube Studio, choose Analytics, then the Content tab (or open a single video’s analytics). The “How viewers find you” section breaks your views down by traffic source. YouTube’s guide to <a href="{REACH}" rel="noopener">understanding your video reach</a> lists every source type, and it is clear about ads: if your video is used as an ad on YouTube, you’ll see “YouTube advertising” as a traffic source. Click the row to see it on its own, and use the date picker to match the days your campaign ran.</p>
<p>If you don’t see the row at all, either no ad has served yet or the data hasn’t caught up. YouTube says traffic source data runs on a 48- to 72-hour delay, while Google Ads reporting is only a few hours behind. That gap is the most common reason a creator thinks “my ad isn’t working” on day one.</p>
<h2>The other traffic sources, in plain words</h2>
<p>Knowing the other rows helps you see what ads did for you beyond the paid views themselves:</p>
<ul>
<li><b>Browse features</b>: the Home feed, Subscriptions and similar surfaces.</li>
<li><b>Suggested videos</b>: recommendations next to or after other videos, plus links in descriptions.</li>
<li><b>YouTube search</b>: people who searched and clicked your video. The search terms are listed on that row.</li>
<li><b>Shorts</b>: views from the vertical Shorts experience.</li>
<li><b>Channel pages, Playlists, End screens, Notifications</b>: views that come from your channel, playlists that include your video, end screens and subscriber alerts.</li>
<li><b>External</b> and <b>Direct or unknown</b>: websites and apps that embed or link your video, and traffic YouTube can’t identify, such as typed URLs or signed-out viewers.</li>
</ul>
<p>A healthy campaign often shows the YouTube advertising row first, followed in the days after by small rises in Browse features, Suggested videos and Channel pages as some of the new viewers come back on their own. YouTube calls those organic views after someone saw your promoted content “follow-on views”.</p>
<h2>How ad views count toward the public view count</h2>
<p>YouTube’s page on <a href="{ADVIEWS}" rel="noopener">YouTube ads and view metrics</a> separates two numbers:</p>
<ul>
<li><b>YouTube public views</b> are added to the view count on your watch page. YouTube says they are counted the moment a video ad starts to play, for in-stream and Shorts ads, and they are not billed.</li>
<li><b>TrueView views</b> are the views you pay for in Google Ads. For skippable in-stream ads, that means the viewer watched 30 seconds (or the whole ad if it is shorter) or clicked the ad. For in-feed ads, it means the viewer clicked through to watch, or watched at least 10 seconds of autoplay. For Shorts ads, it means 10 seconds watched or a click on the ad. Bumper and non-skippable ads don’t produce TrueView views.</li>
</ul>
<p>In YouTube Analytics, YouTube says the Views on the YouTube advertising row equal the public views, and the Engaged views on that row are the TrueView equivalent. So if Google Ads shows fewer views than YouTube Studio, that is expected: the two tools are counting different things.</p>
<h2>Why the numbers don’t always match</h2>
<ul>
<li><b>Timing.</b> Google Ads updates within hours; traffic sources take two to three days. Compare data that is at least 72 hours old.</li>
<li><b>Different metrics.</b> Public views and TrueView views follow different rules, as above.</li>
<li><b>Quality checks.</b> YouTube’s page on <a href="{COUNTED}" rel="noopener">how engagement metrics are counted</a> explains that counts can be slowed, frozen or adjusted while YouTube checks they are legitimate, and that low-quality playbacks are removed.</li>
<li><b>Realtime is an estimate.</b> YouTube says the realtime card in Analytics shows estimates that might not match the watch page.</li>
</ul>
<h2>What to check after a campaign</h2>
<p>Views alone don’t tell you whether a campaign helped. On the YouTube advertising row, look at average view duration: if paid viewers leave in the first seconds, the video’s opening or the targeting needs work. Then look at subscribers gained over the campaign period, and at whether Browse and Suggested traffic rose in the following week. Keep in mind that YouTube says watch hours and subscribers that come from promotions don’t count toward YouTube Partner Program eligibility, so judge ads by discovery, not as a shortcut to monetisation. Real ads are also a world apart from bought views, which break YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a>; see <a href="/blog/is-youtube-promotion-safe.html">is YouTube promotion safe?</a> for the difference, and <a href="/blog/shorts-views-but-no-subscribers.html">Shorts views but no subscribers</a> if your numbers look good but the channel isn’t growing.</p>
<h2>Want a campaign you can check yourself?</h2>
<p>Every campaign I run is a real Google Ads campaign, so the views show up in your own YouTube Studio as YouTube advertising, with normal watch time and drop-off, and you get a summary at the end. Start with <a href="/services/youtube-video-promotion.html">YouTube video promotion</a> (ad spend included), <a href="/services/youtube-shorts-promotion.html">Shorts promotion</a>, or have me <a href="/services/google-ads-for-youtube.html">set up Google Ads on your own account</a> so you see every number in Google Ads too.</p>''',
  faq=[("Do views from YouTube ads count toward my public view count?", "Yes. YouTube says public views from ads are added to the watch-page view count and are counted the moment a video ad starts to play, for in-stream and Shorts ads. They are separate from the TrueView views you pay for in Google Ads."),
       ("Why does Google Ads show fewer views than YouTube Studio?", "Google Ads reports TrueView views, which need 30 seconds watched (or the whole ad if shorter) or a click for skippable ads, and 10 seconds or a click for in-feed and Shorts ads. YouTube Studio’s YouTube advertising row shows public views, which are counted as soon as the ad starts to play."),
       ("How long until ad views show in YouTube Analytics?", "YouTube says traffic source data is on a 48- to 72-hour delay, while Google Ads data is only a few hours behind. Wait about three days before comparing the two.")],
  cta=("Want ads you can see in your own Analytics?", "I run real Google Ads campaigns for your video, with ad spend included. Views show up in YouTube Studio as YouTube advertising.", "do-top-youtube-channel-promotion", "See packages on Fiverr")),
 dict(gig="niche-targeted", path="/blog/youtube-promotion-canada-artists-creators.html", short="YouTube promotion for Canadian creators",
  title="YouTube Promotion for Canadian Artists and Creators: How to Reach Viewers in Canada",
  h1="YouTube promotion for Canadian artists and creators",
  desc="How Canadian musicians and creators can reach more viewers in Canada on YouTube: read your audience by country, plan for English and French, time uploads across time zones, and run Canada-only ads.",
  answer="<b>Short answer:</b> check how many of your viewers are already in Canada, decide whether you are speaking to English-speaking Canada, French-speaking Quebec or both, schedule uploads for the time zones that matter, then use location targeting in YouTube Promote or Google Ads so your ads are shown only to people in Canada or in the provinces and cities you choose. Real ads are allowed; bought views are not.",
  published="2026-12-04", modified="2026-12-04", date_label="4 Dec 2026",
  body=f'''<h2>Start with your Canadian audience today</h2>
<p>Open YouTube Studio and go to the Audience tab. YouTube’s guide to <a href="{AUDIENCE}" rel="noopener">understanding your audience</a> explains the reports that show where your viewers are, which languages they use and when they are on YouTube. Canada shares a border, a lot of media and much of its online culture with the United States, so many Canadian creators find that a large part of their audience is actually American. That is not a problem, but if your goal is Canadian fans (for a tour, a local business or a Canadian music release) you need to know your starting point before you spend money.</p>
<p>Look at which of your existing videos Canadian viewers watch for longest. That video is usually the best one to promote first, because it has already shown it can hold the audience you want.</p>
<h2>English, French or both</h2>
<p>Canada has two official languages, and Quebec in particular has a large French-speaking audience with its own artists, media and search habits. Decide who each video is for:</p>
<ul>
<li><b>English-language content</b> can be aimed at Canada as a whole, with Quebec included or left out depending on your goal.</li>
<li><b>French-language content</b> fits Quebec and French-speaking communities in other provinces. Write the title and description in French so people searching in French can find it.</li>
<li><b>Content for both audiences</b> can use YouTube’s <a href="{TRANSLATE}" rel="noopener">translation tools</a> to add a translated title, description and subtitles. YouTube says translated titles and descriptions can show up in search results for viewers who speak those languages.</li>
</ul>
<p>When you run ads, match the language setting to the video. An English video shown to people who browse in French tends to waste budget, and the reverse is true too.</p>
<h2>Plan around six time zones</h2>
<p>Canada spans six time zones, from Newfoundland in the east to Pacific time in British Columbia. If your viewers are spread across the country, an upload at late afternoon Eastern time lands in the early afternoon on the West Coast, which often works for both. If your audience is concentrated in one place, such as Toronto, Montreal or Vancouver, schedule for that city. The “When your viewers are on YouTube” report in Analytics shows the hours that work best for the viewers you already have.</p>
<h2>Music releases in Canada</h2>
<p>For artists, a release week is when attention matters most. Premiere the video at a time that suits your main Canadian cities, pin a comment with your streaming links, add the video to an artist playlist with your earlier releases, and share the YouTube link (not a re-upload) on your other channels. If you are playing shows, mention the cities and venues in the description when it is genuinely part of the release. If you run ads, aim them at people interested in your genre in Canada rather than a broad worldwide audience. More ideas in <a href="/blog/how-to-promote-music-video-youtube.html">how to promote a music video on YouTube</a>.</p>
<h2>Target Canada in your ads</h2>
<p>Both of YouTube’s legitimate paid options let you choose locations. <a href="{PROMOTE}" rel="noopener">YouTube Promote</a>, inside YouTube Studio, lets you set location, language, demographics and interests in a few minutes. Google Ads video campaigns give more control, including <a href="{LOCATION}" rel="noopener">advanced location options</a> that decide whether ads reach people who are in, or regularly in, your chosen locations, or also people who have shown interest in them. For a Canada-only audience, the presence-based option is the usual choice, because it keeps ads focused on people who are actually in Canada.</p>
<p>You can target all of Canada, or narrow it to provinces such as Ontario, Quebec or British Columbia, or to individual cities. Narrow targeting suits a tour, a local business or a city music scene; national targeting suits a release or a channel launch. For bilingual campaigns, a common approach is two separate campaigns, one English and one French, so you can see which audience responds better.</p>
<h2>Keep it real</h2>
<p>Real ads are shown with a Sponsored label to people who decide whether to watch. Services that “send views” are a different thing, and YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a> prohibits them. YouTube also says that watch hours and subscribers that come from promotions don’t count toward YouTube Partner Program eligibility, so use ads to be discovered by new Canadian viewers, not as a shortcut to monetisation. See <a href="/blog/is-youtube-promotion-safe.html">is YouTube promotion safe?</a> before you pay anyone, and <a href="/blog/youtube-promotion-uk-artists-creators.html">YouTube promotion for UK creators</a> if you are also building an audience in Britain.</p>
<h2>Want it done for you?</h2>
<p>I run country-targeted YouTube campaigns through Google Ads. For Canada, message me on Fiverr before ordering so I can set up a custom offer for Canadian targeting, in English, French or both. Related services: <a href="/services/usa-youtube-promotion.html">country-targeted YouTube promotion</a>, <a href="/services/music-video-promotion.html">music video promotion</a> and <a href="/services/google-ads-for-youtube.html">Google Ads set up on your own account</a>, where you keep full control of the budget and the targeting.</p>''',
  faq=[("Can I promote a YouTube video only to viewers in Canada?", "Yes. YouTube Promote and Google Ads video campaigns both let you choose locations, so you can show ads only to people in Canada, or only in certain provinces or cities."),
       ("Should I make French versions of my videos for Quebec?", "If Quebec matters to you, at least add a French title, description and subtitles with YouTube’s translation tools. For campaigns, run French ads with French videos so the language matches the viewer."),
       ("Do Canadian subscribers from ads count toward monetisation?", "No. YouTube says watch hours and subscribers that come from promotions don’t count toward YouTube Partner Program eligibility. Ads help new viewers discover you; the YPP thresholds still have to be met organically.")],
  cta=("Want Canada-targeted YouTube ads?", "Message me before ordering and I’ll set up a custom offer for Canadian targeting through Google Ads.", "do-targeted-countries-youtube-promotion", "Message me on Fiverr")),
 dict(gig="niche-targeted", path="/blog/youtube-promotion-uk-artists-creators.html", short="YouTube promotion for UK creators",
  title="YouTube Promotion for UK Artists and Creators: How to Reach UK Viewers",
  h1="YouTube promotion for UK artists and creators",
  desc="How UK musicians and creators can reach more UK viewers on YouTube: check your audience by country, publish on UK time, and run ads targeted to the United Kingdom only.",
  answer="<b>Short answer:</b> check where your viewers already come from in YouTube Analytics, make and schedule videos for UK viewers, then use country targeting in YouTube Promote or Google Ads so your ads are shown only to people in the United Kingdom. Paid ads are allowed by YouTube; bought views are not.",
  published="2026-12-03", modified="2026-12-03", date_label="3 Dec 2026",
  body=f'''<h2>Start with where your viewers are now</h2>
<p>Before spending anything, open YouTube Studio and look at the Audience tab. YouTube’s guide to <a href="{AUDIENCE}" rel="noopener">understanding your audience</a> covers the reports that show who is watching, including where they are and when they are on YouTube. If most of your views come from outside the UK, a UK campaign will be reaching new people rather than your existing fans, so set your expectations and your budget accordingly.</p>
<p>It also helps to know which of your videos UK viewers already watch. The video that holds UK viewers best is usually the one to promote first.</p>
<h2>Make videos that feel local</h2>
<p>A UK viewer notices quickly whether a video was made with them in mind. A few simple habits help:</p>
<ul>
<li><b>Use UK wording in titles and descriptions</b> where it fits your niche: the words people in the UK actually type into search.</li>
<li><b>Mention UK places, scenes and references</b> when they are genuinely part of your story, such as the city you record in or the venues you play.</li>
<li><b>Upload when the UK is awake.</b> The UK runs on GMT in winter and BST (one hour ahead) in summer. If you live in another time zone, schedule your upload for UK afternoon or evening rather than your own.</li>
<li><b>Add English captions.</b> They help viewers who watch on mute and make your words easier to follow.</li>
</ul>
<h2>Music releases: build the release around a UK audience</h2>
<p>For artists, a release week is the moment to concentrate attention. Premiere the video at a UK-friendly time, pin a comment with your streaming links, add the video to an artist playlist with your earlier releases, and share the YouTube link (not a re-upload) on your other channels. If you run ads, aim them at people interested in your genre in the UK rather than at a broad worldwide audience. More ideas in <a href="/blog/how-to-promote-music-video-youtube.html">how to promote a music video on YouTube</a>.</p>
<h2>Target the United Kingdom in your ads</h2>
<p>Both of YouTube’s legitimate paid options let you choose locations. <a href="{PROMOTE}" rel="noopener">YouTube Promote</a>, inside YouTube Studio, lets you set location, language, demographics and interests in a few minutes. Google Ads video campaigns give you more control, including <a href="{LOCATION}" rel="noopener">advanced location options</a> that decide whether ads reach people who are in, or regularly in, the locations you choose, or also people who have shown interest in those places. For a UK-only audience, the presence-based option is the usual choice, because it keeps ads focused on people who are actually in the UK.</p>
<p>You can target the whole United Kingdom or narrow it to England, Scotland, Wales, Northern Ireland, or individual cities and regions. Narrow targeting suits a tour, a local business or a city-based scene; national targeting suits a release or a channel launch.</p>
<h2>Keep it real</h2>
<p>Real ads are shown with a Sponsored label to people who choose whether to watch. That is very different from services that “send views”, which YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a> prohibits. YouTube also says that watch hours and subscribers that come from promotions don’t count toward YouTube Partner Program eligibility, so treat ads as a way to be discovered by new UK viewers, not as a shortcut to monetisation. See <a href="/blog/is-youtube-promotion-safe.html">is YouTube promotion safe?</a> for the checks to run before you pay anyone.</p>
<h2>Want it done for you?</h2>
<p>I run country-targeted YouTube campaigns through Google Ads. For UK targeting, message me on Fiverr before ordering so I can set up a custom offer for the United Kingdom. Related services: <a href="/services/usa-youtube-promotion.html">country-targeted YouTube promotion</a>, <a href="/services/music-video-promotion.html">music video promotion</a> and <a href="/services/google-ads-for-youtube.html">Google Ads set up on your own account</a>, where you keep full control of the budget and the targeting.</p>''',
  faq=[("Can I promote a YouTube video only to viewers in the UK?", "Yes. YouTube Promote and Google Ads video campaigns both let you choose locations, so you can show ads only to people in the United Kingdom, or in a specific part of it."),
       ("Do UK subscribers from ads count toward monetisation?", "No. YouTube says watch hours and subscribers that come from promotions don’t count toward YouTube Partner Program eligibility. Ads help new viewers discover you; the YPP thresholds still have to be met organically."),
       ("When should I upload for UK viewers?", "Check the “When your viewers are on YouTube” report in YouTube Analytics. If you live outside the UK, schedule uploads for UK afternoon or evening, remembering the UK switches between GMT and BST.")],
  cta=("Want UK-targeted YouTube ads?", "Message me before ordering and I’ll set up a custom offer for United Kingdom targeting through Google Ads.", "do-targeted-countries-youtube-promotion", "Message me on Fiverr")),
 dict(path="/blog/youtube-promote-vs-google-ads.html", short="YouTube Promote vs Google Ads",
  title="YouTube Ads vs Google Ads: Promote or a Campaign? (2026)",
  h1="YouTube Promote vs Google Ads: which should you use?",
  desc="YouTube ads vs Google Ads explained: when the Promote button is enough, when a Google Ads campaign is better (songs, US/UK-only viewers), and what each counts.",
  answer="<b>Short answer:</b> use YouTube Promote for a quick, simple boost of one video or Short with broad targeting. Use Google Ads when you need precise audiences, specific countries, detailed reporting or several campaigns at once. Both are real ads that YouTube allows; neither is the same as buying views.",
  published="2026-12-02", modified="2026-12-29", date_label="29 Dec 2026",
  body=f'''<p>“YouTube ads” and “Google Ads” are not two rival ad networks. Every ad on YouTube runs on Google’s ad system; the real choice is <b>where you build it</b>: inside YouTube with the Promote button, or in a Google Ads account. YouTube itself describes Promote as powered by Google Ads.</p>
<h2>What YouTube Promote is</h2>
<p><a href="{PROMOTE}" rel="noopener">Promote</a> is YouTube’s built-in tool for turning a video or Short into an ad. On desktop you start it from a video’s menu, the Promote button on the watch page, or the Promotions tab in YouTube Studio; on Android it’s in the video’s menu. You choose a goal (more subscribers, more views or more website clicks), set targeting by location, language, demographics and interests, then pick a budget and how long it runs. Promote shows estimates before you start and live results once it’s running.</p>
<h2>What Google Ads gives you on top</h2>
<p>Promote is a simplified version of the same ad system that powers Google Ads. YouTube’s own help page says that for advanced targeting and in-depth analytics you should build the campaign in Google Ads instead, and that promotions created in YouTube can only be managed in YouTube, not in Google Ads. In practice Google Ads lets you:</p>
<ul>
<li>Target narrower audiences, topics and placements, not just broad interests</li>
<li>Run several campaigns and ad variations, and compare them</li>
<li>Control bids, budgets and schedules in more detail</li>
<li>See deeper reporting, and connect conversion tracking for website goals</li>
</ul>
<h2>Side by side</h2>
<table><thead><tr><th></th><th>YouTube Promote</th><th>Google Ads</th></tr></thead><tbody>
<tr><td>Set-up</td><td>A few minutes inside YouTube</td><td>More steps, more decisions</td></tr>
<tr><td>Targeting</td><td>Location, language, demographics, interests</td><td>All of that plus finer audiences, topics and placements</td></tr>
<tr><td>Reporting</td><td>Simple, in YouTube Studio</td><td>Detailed, with conversion tracking</td></tr>
<tr><td>Management</td><td>Only in YouTube</td><td>Full control in Google Ads</td></tr>
<tr><td>Best for</td><td>Testing one video quickly</td><td>Serious launches, specific countries, ongoing growth</td></tr>
</tbody></table>
<h2>Things that are true for both</h2>
<ul>
<li><b>They’re real ads.</b> Viewers see a sponsored video and choose to watch. That’s allowed, unlike bought views, which break YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a>.</li>
<li><b>They don’t help YPP thresholds.</b> YouTube says watch hours and subscribers that come from promotions don’t count toward YouTube Partner Program eligibility.</li>
<li><b>They don’t hurt organic reach.</b> YouTube says promotions don’t affect your channel’s or video’s organic performance.</li>
<li><b>Your video still has to earn the watch.</b> A weak hook or thumbnail wastes budget on either platform.</li>
</ul>
<h2>Choosing countries: “show to viewers in these countries”</h2>
<p>Both tools let you pick where viewers are. In Promote you choose the locations, languages, demographics and interests that matter to you, so you can limit a promotion to, say, the United States, the United Kingdom or Canada. Google Ads adds finer options: a whole country, an area within it or a radius around a place, plus the choice between people who are in a location and people who show interest in it. Google says <a href="{LOCTARGET}" rel="noopener">location targeting</a> uses signals such as settings, devices and behaviour and can’t be 100% accurate, so a few views from elsewhere are normal with either tool. Our guide to <a href="/blog/youtube-ads-location-targeting-us-uk-canada.html">location targeting for the US, UK and Canada</a> walks through the settings.</p>
<h2>Promoting a song or music video</h2>
<p>For one new single and a fan base that is still small, Promote is a fair first test: pick the music interests, a country or two and a short timeline, and see whether new viewers watch to the end. When you want to reach fans of specific similar artists, run a release-week plan across several videos, or split the budget by country, Google Ads is the better tool. See <a href="/blog/target-youtube-ads-fans-of-similar-artists.html">targeting fans of similar artists</a> and <a href="/blog/how-to-promote-music-video-youtube.html">how to promote a music video on YouTube</a>.</p>
<h2>Where you see the results</h2>
<p>A Promote campaign reports in the Promotions tab of YouTube Studio, with live results and follow-on views: the organic views people make after seeing the promoted video. A Google Ads campaign reports in Google Ads. With either one, YouTube Analytics shows the paid views under the “YouTube advertising” traffic source, as YouTube’s guide to <a href="{REACH}" rel="noopener">understanding your video reach</a> explains, so you can compare paid and organic side by side; see <a href="/blog/youtube-ad-views-in-analytics.html">what advertising views mean in Analytics</a>.</p>
<h2>Which should you pick?</h2>
<p>Pick <b>Promote</b> if you want to test whether a video resonates with new people and you’re fine with broad targeting. Pick <b>Google Ads</b> if you need US-only or UK-only viewers, fans of a specific genre, website sales or leads, or you’re promoting several videos at once. If you don’t want to learn Google Ads, a specialist can run it for you: see <a href="/services/youtube-video-promotion.html">YouTube video promotion</a> (ad spend included) or <a href="/services/google-ads-for-youtube.html">Google Ads setup on your own account</a>. Related: <a href="/blog/youtube-promotion-cost.html">what promotion costs</a> and <a href="/blog/is-youtube-promotion-safe.html">is YouTube promotion safe?</a></p>''',
  faq=[("Is YouTube Promote the same as Google Ads?", "Promote is a simplified ad tool inside YouTube that runs on the same ad system. Google Ads gives more targeting, control and reporting, and promotions made in YouTube can only be managed in YouTube."),
       ("Do subscribers from YouTube Promote count for monetization?", "No. YouTube says watch hours and subscribers from promotions don’t count toward YouTube Partner Program eligibility."),
       ("Is there a difference between YouTube ads and Google Ads?", "YouTube ads run on Google’s ad system either way. The difference is the tool: Promote inside YouTube is quick and simple, while a Google Ads account gives finer targeting, several campaigns and deeper reporting."),
       ("Can I use YouTube Promote on iPhone?", "YouTube’s help page lists Promote on desktop and Android. If you’re on iPhone, use YouTube Studio on a computer.")],
  cta=("Want Google Ads done for you?", "Targeted YouTube ads to the right viewers, ad spend included, from $10.", "do-top-youtube-channel-promotion", "See video promotion on Fiverr")),
 dict(path="/blog/is-youtube-promotion-safe.html", short="Is YouTube promotion safe?",
  title="Is YouTube Promotion Safe? Are the Subscribers Real?",
  h1="Is YouTube promotion safe, and are the views and subscribers real?",
  desc="Is paid YouTube promotion safe for your channel? What YouTube’s fake engagement policy allows and bans, why a promoter you hire can get you penalised, whether promoted subscribers are real, and 6 checks before you pay. Based on YouTube Help.",
  answer="<b>Short answer:</b> promotion is safe when it runs as real, labelled ads through Google Ads or YouTube’s own Promote tool: real people see the ad and choose whether to watch or subscribe, so those viewers are real. It isn’t safe when a service “sends” views or subscribers through bots, view exchanges or hidden players. YouTube says a promoter you hire can get your videos removed or your channel taken down, so check the method before you pay.",
  published="2026-12-02", modified="2026-12-23", date_label="23 Dec 2026",
  body=f'''<h2>What YouTube bans</h2>
<p>YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a> says it doesn’t allow anything that artificially increases views, likes, comments or other metrics, either through automatic systems or by serving videos to unsuspecting viewers. It considers engagement legitimate when a human’s main intent is to genuinely interact with the content, and illegitimate when it comes from coercion or deception, or exists only for financial gain. Sub-for-sub offers (“I’ll subscribe if you subscribe”) are named as not allowed too.</p>
<p>The same page has a warning every creator should read before hiring help: <b>if you hire someone to promote your channel, their decisions may affect your channel.</b> Any method that breaks the policy can lead to content removal or a channel takedown, whether you did it or someone you hired did. YouTube’s <a href="{INVALID}" rel="noopener">invalid traffic guidance</a> adds that services selling “real” traffic can still be artificial, and that such views may be removed from your counts.</p>
<h2>What happens if a channel breaks the policy</h2>
<p>According to YouTube, violating content is removed and you get an email. A first violation of the Community Guidelines usually brings a warning with no channel penalty, and you can take a policy training so it expires after 90 days. Further violations can lead to strikes, and three strikes within 90 days can lead to termination. Severe or repeated abuse can end a channel straight away. In practice, the bigger cost is often quieter: bought views that are removed, and Analytics full of traffic that never watches or returns.</p>
<h2>What YouTube allows: real ads</h2>
<p>Advertising your own video is normal and supported. YouTube built <a href="{PROMOTE}" rel="noopener">Promote</a> into YouTube Studio so creators can turn a video into an ad and choose locations, languages and interests. Google Ads video campaigns use the same ad system with more control. Viewers see a labelled ad and decide for themselves whether to watch, so nothing is forced or faked.</p>
<h2>Are subscribers from YouTube promotion real?</h2>
<p>From real ads, yes: an ad can’t subscribe anyone. It puts your video in front of people, and the ones who like it may subscribe on their own. That’s also why no honest provider can promise an exact subscriber count. Subscribers from services that guarantee a number are a different matter; they often come from exchanges or accounts that never watch, and they don’t help your next video get seen. If your videos get views but few subscribers, the fix is usually the content and the path to more videos, not more traffic. See <a href="/blog/first-1000-youtube-subscribers.html">how to get your first 1,000 subscribers</a>.</p>
<h2>Can you buy views on YouTube?</h2>
<p>You can pay for <b>advertising</b>, which buys the chance to be seen by people who might watch. You can’t safely buy <b>views</b> as a fixed product: guaranteed views for a set price are what the fake engagement policy describes. The difference shows in YouTube Analytics. Ad views appear under the YouTube advertising traffic source with normal watch time and drop-off; see <a href="/blog/youtube-ad-views-in-analytics.html">how ad views show in Analytics</a>.</p>
<h2>Does promoting YouTube videos work?</h2>
<p>It works when the video is ready for new viewers: a clear title, a thumbnail worth clicking and an opening that holds attention. Promotion then speeds up discovery among people who are likely to care. It works poorly on a video people skip organically, because ads amplify what a video already does. Before paying, read <a href="/blog/youtube-thumbnail-and-hook-before-ads.html">fix your thumbnail and hook before paying for ads</a>, and compare options in <a href="/blog/youtube-ads-vs-organic-promotion.html">YouTube ads vs organic promotion</a>.</p>
<h2>Six checks before you pay anyone</h2>
<p>For a longer version with the types of provider compared and the questions to ask, see <a href="/blog/how-to-choose-youtube-promotion-service.html">how to choose a legit YouTube promotion service</a>.</p>
<ol>
<li><b>The method is named.</b> A safe provider says “Google Ads” or “YouTube Promote”. Vague phrases like “our network” or “partner sites” are a warning sign.</li>
<li><b>No exact guarantees.</b> Ads deliver impressions; how many people watch depends on your video. Promising an exact number of views or subscribers usually means artificial traffic.</li>
<li><b>You can see the targeting.</b> Countries, interests, topics: you should know who the ad is shown to.</li>
<li><b>Analytics shows advertising traffic.</b> In YouTube Studio, ad views appear under YouTube advertising. A sudden spike from unknown external sites with near-zero watch time is suspicious.</li>
<li><b>Viewing looks human.</b> Real viewers drop off naturally, and some like, comment or subscribe. Flat retention with no engagement isn’t human.</li>
<li><b>Your video is checked first.</b> Real ads go through Google’s policy review, so a legitimate provider asks about your content before taking the job.</li>
</ol>
<h2>How I run promotion</h2>
<p>My YouTube promotion runs mainly through Google Ads video campaigns, shown as labelled ads to people interested in your niche, with no bots, view exchanges or click farms. Results depend on your video, so I don’t guarantee fixed numbers. See <a href="/services/youtube-video-promotion.html">YouTube video promotion</a>, <a href="/services/youtube-shorts-promotion.html">Shorts promotion</a>, <a href="/services/usa-youtube-promotion.html">USA-targeted promotion</a> or <a href="/services/organic-youtube-promotion.html">organic YouTube promotion</a>.</p>''',
  faq=[("Can paid promotion get my YouTube channel banned?", "Real ads through Google Ads or YouTube Promote are allowed. YouTube’s fake engagement policy bans artificially inflated views, likes and subscribers, and says that methods used by someone you hire to promote your channel can also lead to content removal or a channel takedown."),
       ("Are subscribers from YouTube promotion real?", "From real ads, yes: the ad only shows your video, and viewers choose whether to subscribe. Services that guarantee an exact number of subscribers usually rely on exchanges or inactive accounts, which YouTube’s policy doesn’t allow."),
       ("Can you buy views on YouTube?", "You can pay for advertising that shows your video to real people, but buying a fixed number of views is what YouTube’s fake engagement policy prohibits. Ad views show in YouTube Analytics under the YouTube advertising traffic source.")],
  cta=("Promote your video the safe way", "Labelled Google Ads to real viewers in your niche, ad spend included, from $10. No bots, exchanges or guaranteed numbers.", "do-top-youtube-channel-promotion", "See video promotion on Fiverr")),

 dict(path="/blog/youtube-promotion-cost.html", short="YouTube promotion cost",
  title="How Much Does It Cost to Promote a YouTube Video?",
  h1="How much does it cost to promote a YouTube video in 2026?",
  desc="YouTube video promotion pricing for 2026: what YouTube Promote charges, what it costs to boost a video or channel, what a promotion package should include, Google Ads setup, packages from $10.",
  answer="<b>Short answer:</b> you can start with a few dollars in YouTube’s own Promote tool, pay for a done-for-you package from $10 (ad spend included), or have a specialist build campaigns in your own Google Ads account. What you’re really paying for is ad budget plus the skill to reach the right viewers.",
  published="2026-12-02", modified="2026-12-30", date_label="30 Dec 2026",
  body=f'''<h2 id="prices">YouTube promotion prices at a glance</h2>
<p>These are my current Fiverr prices for each YouTube promotion service, with what each package covers. The YouTube video, Shorts and music packages include the ad spend; with Google Ads setup you pay the ad spend to Google directly.</p>
{price_glance()}
<p class="small">Prices as listed on Fiverr on 30 December 2026. Some are year-end offer prices and can change; the Fiverr gig page always shows the current price. Views, subscribers and engagement depend on your video, so no package guarantees fixed numbers.</p>
<h2>Option 1: do it yourself with YouTube Promote</h2>
<p><a href="{PROMOTE}" rel="noopener">Promote</a> lives in YouTube Studio. You pick a video, a goal, broad targeting, a budget and an end date. Google’s <a href="{PLAYBOOK}" rel="noopener">Promote creator playbook</a> says results can start from as little as $5, though it recommends a bigger budget for meaningful results. It suits creators testing one video who are fine with broad targeting.</p>
<h2 id="youtube-charge">How much does YouTube charge to promote a video?</h2>
<p>YouTube doesn’t sell promotion at a fixed price per video. According to YouTube’s help page on <a href="https://support.google.com/youtube/answer/16869935" rel="noopener">creating and managing promotions</a>, you set a <b>budget and an end date</b>, and the promotion runs as a YouTube Ads campaign billed through a Google Ads account linked in YouTube Studio (you can link an existing one or create a new one the first time). The <b>Cost</b> figure in Studio shows what you’ve spent so far and won’t exceed the budget you set. So the honest answer to “how much does it cost” is: whatever budget you choose, from a few dollars upward.</p>
<p>A few rules from the same page are worth knowing before you spend anything:</p>
<ul>
<li>The video must be <b>public or unlisted</b>, at least <b>10 seconds</b> long and meet Google’s ad policies.</li>
<li>You choose the goal, then the language, country, age, gender and interests of the viewers you want. Picking the US, UK or Canada is a targeting choice, not a separate product.</li>
<li>When you set the budget, Promote shows <b>estimates</b> for engagements, views and impressions, so you can compare a few budgets before launching.</li>
<li>You can pause, edit or end a promotion early from the Promotions tab, and rerun a past one with the same settings.</li>
<li>Subscribers and watch time earned through Promote <b>don’t count toward YouTube Partner Program eligibility</b>, and YouTube says promotion performance doesn’t affect organic recommendations.</li>
</ul>
<h2 id="boost">How much does it cost to boost a YouTube video or channel?</h2>
<p>“Boosting” is the word many people use, but on YouTube the built-in way to pay for extra reach is <b>Promote</b>, and it works on one video at a time. The price works the same way as above: you set a budget and an end date, and you can’t be charged more than that budget. Before you launch, Promote shows estimated engagements, views and impressions for the budget you enter, so the quickest way to see what a boost would cost for your video is to open <b>Content &gt; Promotions &gt; New Promotion</b> in YouTube Studio and try two or three budgets without launching.</p>
<p>There is no separate price for boosting a whole channel. YouTube says Promote can help bring new subscribers to your channel, so to grow a channel you promote one of its videos and choose a goal such as subscribers. Pick the video that already turns viewers into subscribers best: in YouTube Analytics, compare subscribers gained per video and promote the strongest one, not simply the newest. If you want several videos promoted at once, a <a href="/services/promote-multiple-youtube-videos.html">multi-video promotion</a> gives each one its own targeting, from $30 for two videos.</p>
<h2 id="packages">What a YouTube promotion package should include</h2>
<p>If you compare done-for-you packages instead of running Promote yourself, check that each listing answers four questions before you pay:</p>
<ul>
<li><b>How many people the ad is shown to</b>, and where: worldwide, or a named country such as the US. A package that promises a fixed number of <i>views</i> or <i>subscribers</i> is a warning sign, because real ads can only control who sees the video, not who chooses to watch or subscribe.</li>
<li><b>Whether ad spend is included</b> in the price, or paid by you to Google on top of a setup fee.</li>
<li><b>Which ad system is used</b>, such as Google Ads video campaigns. Real ad views show in YouTube Analytics under the YouTube advertising traffic source; see <a href="/blog/youtube-ad-views-in-analytics.html">YouTube advertising views in Analytics</a>.</li>
<li><b>What report you get</b> at the end, so you can work out the cost per view and per subscriber yourself.</li>
</ul>
<p>For reference, my own packages state each of these on Fiverr: for example, the <a href="/services/youtube-video-promotion.html">YouTube video promotion</a> Basic package is $10 to promote one video to 1,000 niche-related viewers worldwide with ad spend included, and the <a href="/services/usa-youtube-promotion.html">USA package</a> starts at $125 for 1,000 viewers in the US. None of them guarantee views or subscribers.</p>
<h2>How to work out what each view or subscriber really cost</h2>
<p>Whatever route you choose, judge it by your own numbers rather than by promises. In YouTube Studio, divide the promotion’s <b>Cost</b> by its <b>Views</b> to get your cost per view, and by <b>Subscribers</b> to get your cost per subscriber. Promote counts a subscriber when someone subscribes after watching at least 10 seconds or clicking the promotion within the past 3 days. Run a small test first, note those two numbers, then decide whether a bigger budget is worth it for that video. If the cost per view is high, the fix is usually the thumbnail and first seconds, not more money: see <a href="/blog/youtube-thumbnail-and-hook-before-ads.html">fix your thumbnail and hook before paying for ads</a>.</p>
<h2>Option 2: Google Ads on your own account</h2>
<p>Google Ads gives far more control: specific topics and placements, keywords, countries, formats and bids. Your ad spend is whatever you set. The cost is your time to learn it, or a specialist to set it up. My <a href="{F}set-up-google-ads-for-your-youtube-videos" rel="noopener">Google Ads setup for YouTube</a> costs $155 to $495 for setup and management, and you pay ad spend directly to Google.</p>
<h2>Option 3: done-for-you packages</h2>
<p>A specialist runs the ads with the ad spend included in a fixed price, so you only send a link. See the <a href="#prices">price table at the top of this page</a> for every package, from $10 for 1,000 niche viewers worldwide to $625 for 5,000 viewers in the USA.</p>
<h2>What changes the price</h2>
<ul>
<li><b>Country.</b> US, UK and Canadian viewers cost more to reach than a worldwide audience.</li>
<li><b>How narrow the targeting is.</b> Tight interests cost more per viewer but bring better viewers.</li>
<li><b>Your video.</b> A strong hook and thumbnail mean more people choose to watch, which lowers the cost of each view.</li>
<li><b>The goal.</b> Views, subscribers and website clicks are priced differently by the ad system.</li>
</ul>
<h2>What not to pay for</h2>
<p>Very cheap packages promising thousands of guaranteed views or subscribers usually aren’t ads at all. YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a> bans artificial views, so those numbers can be removed and put your channel at risk. Read <a href="/blog/is-youtube-promotion-safe.html">how to tell real ads from fake views</a> before you buy.</p>''',
  faq=[("What is the minimum budget to promote a YouTube video?", "Google’s Promote creator playbook says results can start from as little as $5, but it recommends a larger budget for meaningful results."),
       ("How much does YouTube charge to promote a video?", "There is no fixed price. In YouTube Promote you set your own budget and end date, the campaign is billed through a linked Google Ads account, and spend never goes above the budget you set. Promote shows estimated views and engagements for the budget before you launch."),
       ("How much does it cost to boost a YouTube video?", "On YouTube, boosting a video means promoting it with Promote in YouTube Studio. You choose the budget and end date yourself, spend never goes above that budget, and Promote shows estimated views and engagements for the budget before you launch, so the cost is whatever you decide to spend."),
       ("Do subscribers from paid promotion count toward monetization?", "Not when they come from YouTube Promote: YouTube’s help page says subscribers and watch time earned through Promote don’t count toward YouTube Partner Program eligibility. They are still real viewers who chose to subscribe.")],
  cta=("Start from $10", "Done-for-you YouTube promotion with the ad budget included.", "do-top-youtube-channel-promotion", "See packages on Fiverr")),

 dict(path="/blog/how-to-promote-youtube-video.html", short="How to promote a YouTube video",
  title="How to Promote a YouTube Video: 10 Free and Paid Ways",
  h1="How to promote a YouTube video: 10 free and paid ways that work in 2026",
  desc="How to promote your YouTube video step by step: free ways (title, thumbnail, search, Shorts, playlists, end screens, sharing) and paid ways (Promote, Google Ads).",
  answer="<b>Short answer:</b> first make the title, thumbnail and opening earn the click, then use the free ways (search wording, a Short that links to the video, playlists, end screens, sharing where your audience already is) and, if you want reach beyond people who already find you, a real ad through YouTube Promote or Google Ads. Check Traffic sources in YouTube Analytics to see which one worked.",
  published="2026-06-12", modified="2026-12-31", date_label="31 Dec 2026",
  body=f'''<p>Promoting a YouTube video means getting it in front of people who don’t yet know it exists. YouTube sends viewers through a handful of routes, and each route has a free way and a paid way to use it. YouTube’s help page on <a href="{REACH}" rel="noopener">traffic sources</a> lists them: <b>YouTube search</b>, <b>Browse features</b> (the home page and subscription feed), <b>Suggested videos</b>, <b>Shorts</b>, <b>Playlists</b>, <b>End screens</b>, <b>External</b> (websites and apps that link to or embed the video) and <b>YouTube advertising</b>. The ten steps below work through those routes in the order that wastes the least effort.</p>
<h2>Free ways to promote a YouTube video</h2>
<h3>1. Fix the title and thumbnail before anything else</h3>
<p>Every other step sends people to your title and thumbnail, so if they don’t earn the click, the promotion is wasted. YouTube’s <a href="{TITLETIPS}" rel="noopener">thumbnail and title tips</a> say that 90% of the best-performing videos have custom thumbnails. They recommend keeping titles accurate and short, putting the most important words first, and limiting all caps and emoji; for thumbnails, a simple design, a large subject and an easy-to-read font if you add text. If you can, test two versions with YouTube’s <a href="{ABTEST}" rel="noopener">Test &amp; Compare</a> feature.</p>
<h3>2. Use the words people search for</h3>
<p>YouTube’s tips for <a href="{DESCTIPS}" rel="noopener">video descriptions</a> recommend using your one or two main words in both the title and the description, and describing the video in the first lines that show before “Show more”. Type your topic into YouTube search and read the autocomplete suggestions: they are phrases real people search. A title that matches one of them keeps bringing search traffic long after launch day. Step by step: <a href="/blog/youtube-video-title-for-search.html">how to write a YouTube title for search</a>.</p>
<h3>3. Make the first 30 seconds deliver the promise</h3>
<p>A viewer who clicks and leaves straight away tells YouTube the video didn’t match the title. Open with the thing the title promised, not a long intro. Add <a href="{CHAPTERS}" rel="noopener">chapters</a> to longer videos so people can jump to the part they came for instead of leaving.</p>
<h3>4. Cut a Short that links to the video</h3>
<p>Shorts have their own traffic source and reach people who don’t follow you yet. Cut the strongest 20 to 40 seconds into a Short and add the full video as its <a href="{RELATED}" rel="noopener">related video</a>, which shows as a link viewers can tap. Make the Short work on its own, so it earns the tap rather than just teasing.</p>
<h3>5. Put it in a playlist and on your end screens</h3>
<p>Playlists and <a href="{ENDSCREEN}" rel="noopener">end screens</a> are both traffic sources in YouTube Analytics. Add the new video to a playlist with your related videos, and point the end screens of your most-watched older videos to it. Your existing viewers then carry the new video forward.</p>
<h3>6. Share it where your audience already is</h3>
<p>Post it to your newsletter, website, Discord, group chats and the communities where your topic is welcome. Embeds and links show up as <b>External</b> traffic. Add something useful to each post rather than a bare link, follow each community’s rules, and never paste links into other creators’ comment sections: repetitive link comments are treated as spam.</p>
<h3>7. Collaborate with a creator in your niche</h3>
<p>A guest appearance, a shout-out or a joint video puts you in front of an audience that already trusts that creator. The Audience tab in YouTube Analytics shows which other channels your viewers watch, which is a good list of people to ask.</p>
<h2>Paid ways to promote a YouTube video</h2>
<h3>8. Boost it with YouTube Promote</h3>
<p>YouTube’s <a href="{PROMOTE}" rel="noopener">Promote</a> tool is a simplified advertising tool “powered by Google Ads” that puts videos and Shorts in front of new audiences. You start it from the Promote button on the watch page, the three-dot menu of a video, or the <b>Promotions</b> tab under <b>Content</b> in YouTube Studio, pick a goal such as views, subscribers or website clicks, and target by location, language, demographics and interests. YouTube’s page on <a href="https://support.google.com/youtube/answer/16869935" rel="noopener">creating promotions</a> says the video must be public or unlisted and at least 10 seconds long, and you set a budget and end date that spending won’t exceed. Note that subscribers and watch hours gained through Promote don’t count toward YouTube Partner Program thresholds.</p>
<h3>9. Run a Google Ads video campaign</h3>
<p>For more control over audiences, placements and reporting, build a video campaign in Google Ads instead. It lets you target by interests, topics, keywords and custom segments, and set country targeting precisely. Compare the two options in <a href="/blog/youtube-promote-vs-google-ads.html">YouTube Promote vs Google Ads</a>, and check budgets in <a href="/blog/youtube-promotion-cost.html">how much it costs to promote a YouTube video</a>.</p>
<h3>10. Or hire someone to run the ads</h3>
<p>If you don’t want to learn ad settings, a promotion service can run the campaign for you. The test of a real one is simple: it runs ads that carry a Sponsored label and never sells a fixed number of views or subscribers, because bought views break YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a>. My <a href="/services/youtube-video-promotion.html">YouTube video promotion service</a> runs Google Ads to viewers in your niche, with ad spend included, from $10 for Basic, $30 for Standard and $90 for Premium; for slower discovery without ads see <a href="/services/organic-youtube-promotion.html">organic YouTube promotion</a>. Before you hire anyone, read <a href="/blog/how-to-choose-youtube-promotion-service.html">how to choose a YouTube promotion service</a>.</p>
<h2>How to tell which promotion worked</h2>
<p>In YouTube Studio, open the video’s Analytics and check three numbers a week after each step:</p>
<ul>
<li><b>Traffic sources:</b> which route (search, Shorts, suggested, external, advertising) brought the views.</li>
<li><b>Impressions click-through rate:</b> whether people choose your thumbnail when they see it.</li>
<li><b>Average view duration and retention:</b> whether viewers stay once they click.</li>
</ul>
<p>Paid views show under <b>YouTube advertising</b>; see <a href="/blog/youtube-ad-views-in-analytics.html">how ad views show in YouTube Analytics</a>. Fix the weakest number first, then promote again. For the long-term organic side, read <a href="/blog/organic-youtube-promotion-what-works.html">what really works in organic YouTube promotion</a>.</p>''',
  faq=[("How can I promote my YouTube video for free?", "Fix the title and thumbnail, use the words people search in the title and description, cut a Short that links to the video, add it to a playlist and to end screens of older videos, share it where your audience already is and collaborate with creators in your niche."),
       ("What’s the fastest way to promote a YouTube video?", "A real ad through YouTube Promote or a Google Ads video campaign reaches new viewers as soon as it is approved. Free methods build more slowly but keep working over time."),
       ("Is it safe to pay for YouTube video promotion?", "Paying for real ads is allowed: they carry a Sponsored label and are watched by people who chose to watch. Buying fixed numbers of views or subscribers breaks YouTube’s fake engagement policy and can get them removed."),
       ("Should I share my video in comment sections of other videos?", "No. YouTube treats repetitive, untargeted link comments as spam. Share where the topic is welcome and add something useful.")],
  cta=("Want the ads part done for you?", "Google Ads to viewers in your niche, ad spend included, from $10.", "do-top-youtube-channel-promotion", "See video promotion on Fiverr")),

 dict(path="/blog/youtube-ads-vs-organic-promotion.html", short="YouTube ads vs organic",
  title="YouTube Ads vs Organic Promotion: Which Is Better for Your Channel?",
  h1="YouTube ads vs organic promotion: which is better for your channel?",
  desc="YouTube ads vs organic promotion compared: speed, cost, targeting, monetization and long-term growth, plus how to measure both in YouTube Studio.",
  answer="<b>Short answer:</b> neither is better on its own. Ads are faster and let you choose countries and interests, but stop when the budget stops, and subscribers from YouTube Promote don’t count toward monetization. Organic growth is slower but free and compounding. Most channels do best fixing the video organically first, then putting a small ad budget behind the videos that already hold viewers.",
  published="2026-06-12", modified="2026-12-27", date_label="27 Dec 2026",
  body=f'''<h2>What “organic” and “paid” mean on YouTube</h2>
<p><b>Organic promotion</b> is every way a video gets found without paying YouTube: search, suggested videos, the home feed, Shorts, playlists, your community and links shared on other sites. <b>Paid promotion</b> means a labelled ad, run through <a href="{PROMOTE}" rel="noopener">Promote in YouTube Studio</a> or a Google Ads video campaign. Anything sold as “views” or “subscribers” that isn’t one of these is neither: it’s fake engagement.</p>
<h2>Side by side</h2>
<table><thead><tr><th></th><th>Ads</th><th>Organic</th></tr></thead><tbody>
<tr><td>Speed</td><td>Starts once the ad is approved</td><td>Builds over weeks and months</td></tr>
<tr><td>Cost</td><td>Ad budget, plus help if you hire it</td><td>Your time (or a service fee)</td></tr>
<tr><td>Control</td><td>Choose language, country, age, gender, interests</td><td>The algorithm decides who sees it</td></tr>
<tr><td>Who you reach</td><td>People who don’t know you yet</td><td>Mostly people already near your niche</td></tr>
<tr><td>Monetization (YPP)</td><td>Promote subscribers and watch time don’t count</td><td>Counts</td></tr>
<tr><td>How long it lasts</td><td>Stops when spend stops, though real subscribers stay</td><td>Can keep bringing views for years</td></tr>
</tbody></table>
<h2>What each one costs</h2>
<p>Organic promotion costs nothing in fees, but it costs time: better titles and thumbnails, Shorts cut from the video, playlists and sharing it where the topic is welcome. A paid promotion is billed through the Google Ads account you link in YouTube Studio. You set a budget and an end date, and YouTube’s help page on <a href="https://support.google.com/youtube/answer/16869935" rel="noopener">creating promotions</a> says the cost will not exceed the budget you set. For what a realistic budget looks like, see <a href="/blog/youtube-promotion-cost.html">how much it costs to promote a YouTube video</a>.</p>
<h2>Do ads help or hurt organic growth?</h2>
<p>Two points from YouTube’s own help pages matter here. First, the performance of a Promote campaign does not affect organic recommendations, so a weak ad won’t push your video down, and a strong ad doesn’t buy you a spot in suggested videos. Second, YouTube says paid viewers may show different retention and click-through rates from your regular audience, because they are new to your channel. So don’t judge a video only by its paid traffic.</p>
<p>Ads can still feed organic growth indirectly. The Reach tab in YouTube Studio reports <b>follow-on views</b>: organic views you get when someone watches your videos after seeing your promoted content (<a href="https://support.google.com/youtube/answer/9314355" rel="noopener">YouTube Help: Understand your video reach</a>). A viewer who arrives through an ad, likes the video and subscribes may keep watching for free.</p>
<h2>When ads make sense</h2>
<ul><li>A new release you want seen in its first week</li><li>A new channel with no audience to share with yet</li><li>A video that needs a specific country, like the US, UK or Canada</li><li>Testing which video or thumbnail resonates before investing more</li></ul>
<h2>When organic should come first</h2>
<ul><li>The packaging isn’t working yet (low click-through rate)</li><li>Viewers leave in the first seconds (weak retention)</li><li>You have an engaged community you haven’t told yet</li><li>Your goal is reaching the monetization threshold, which promoted subscribers and watch time won’t help</li></ul>
<p>Ads amplify what a video already does. If people don’t click or stay, fix that first: <a href="/blog/youtube-thumbnail-and-hook-before-ads.html">fix your thumbnail and hook before paying for ads</a>. For the free side, see <a href="/blog/organic-youtube-promotion-what-works.html">organic YouTube promotion: what really works</a>.</p>
<h2>How to compare the results fairly</h2>
<ol><li>In YouTube Studio, open the video, then Insights and the Reach tab. The traffic source types report shows how viewers found it, with ad views listed separately from search, suggested videos and external sites.</li>
<li>Compare average view duration for the advertising traffic with your organic sources. A large gap is normal for new viewers; a near-zero watch time is not.</li>
<li>In the Promotions tab, check cost, views and subscribers. Promote counts a subscriber when someone subscribes after watching at least 10 seconds or clicking the promotion within the past 3 days.</li>
<li>Watch follow-on views and organic traffic in the weeks after the campaign, not just during it.</li></ol>
<h2>How to combine them</h2>
<ol><li>Publish, then share with your existing audience.</li><li>Check click-through rate and retention after a few days.</li><li>Put ad budget behind the videos that hold attention, in the countries you care about.</li><li>Cut Shorts from those videos to keep new viewers coming. For Shorts specifically, read <a href="/blog/youtube-shorts-promotion-guide.html">organic vs paid growth for YouTube Shorts</a>.</li></ol>
<p>Only use real ads: YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a> bans bought or artificial views. More: <a href="/blog/is-youtube-promotion-safe.html">is YouTube promotion safe?</a> If you’d rather have help, compare <a href="/services/organic-youtube-promotion.html">organic YouTube promotion</a> with ad-based <a href="/services/youtube-video-promotion.html">YouTube video promotion</a>.</p>''',
  faq=[("Is YouTube organic promotion better than ads?", "Not always. Organic is free and lasts, but it’s slow and you can’t choose countries. Ads are fast and targetable but stop when spending stops. Most channels use organic work to make a video worth watching and ads to get it in front of the right people sooner."),
       ("Do YouTube ads help organic growth?", "Not directly: YouTube says Promote performance does not affect organic recommendations. Indirectly, yes: viewers who find you through an ad can subscribe and watch more, which YouTube reports as follow-on views."),
       ("Do subscribers from YouTube Promote count toward monetization?", "No. YouTube says subscribers and watch time earned through Promote don’t count toward YouTube Partner Program eligibility."),
       ("Can I grow without paying for ads?", "Yes, through search, suggested videos, Shorts, playlists and collaborations. It’s usually slower, especially for a new channel.")],
  cta=("Give your best video a push", "Labelled Google Ads to the right audience, ad spend included.", "do-top-youtube-channel-promotion", "See video promotion on Fiverr")),

 dict(path="/blog/how-to-promote-youtube-shorts-2026/", short="Promote YouTube Shorts in 2026",
  title="How to Promote YouTube Shorts in 2026 (and Boost a Short)",
  h1="How to promote YouTube Shorts in 2026: organic steps and how to boost a Short",
  desc="How to promote YouTube Shorts: hooks, search titles, related videos, the Shorts metrics to watch, and how to boost a Short with YouTube’s Promote button.",
  answer="<b>Short answer:</b> win the first second, make the Short satisfying to rewatch, link it to a related long video and post consistently. Then check “Stayed to watch” in YouTube Studio, and boost the Short that holds viewers best with the Promote button (desktop or Android) or a Google Ads campaign. Skip anything that sells views.",
  published="2026-06-15", modified="2026-12-29", date_label="29 Dec 2026",
  body=f'''<h2>What counts as a Short in 2026</h2>
<p>A Short is a vertical or square video up to three minutes long. YouTube’s help page on <a href="{SHORTS3}" rel="noopener">three-minute Shorts</a> explains which uploads are treated as Shorts and which music you can use in longer ones. Shorts are shown in the Shorts feed, on your channel’s Shorts tab and in search results, so one good Short can keep finding viewers for months.</p>
<h2>1. Win the first second</h2>
<p>In the Shorts feed, viewers decide almost instantly. Open on the most interesting frame, put the hook on screen in text, and cut any intro, logo or “hey guys”. A useful test: mute the Short and watch only the first second. If it doesn’t make you curious, rework it.</p>
<ul><li>Start mid-action or with the result, then show how you got there</li><li>Use a short on-screen line that states the promise of the Short</li><li>Keep text inside the safe area so the title and buttons don’t cover it</li></ul>
<h2>2. Make it worth rewatching</h2>
<p>Short, tight edits with a clear payoff keep people watching. Cut every pause, change the shot every few seconds, and make sure the payoff lands before the end. Endings that flow naturally back into the opening frame encourage a second watch.</p>
<h2>3. Write a title and description people search for</h2>
<p>Shorts also appear in YouTube search. Use the words your audience would type in the title, such as the song name and artist, the product, or the question the Short answers. Add one or two relevant hashtags rather than a long list.</p>
<h2>4. Link Shorts to your long videos</h2>
<p>You can <a href="{RELATED}" rel="noopener">add a related video</a> to a Short in YouTube Studio. It shows as a link in the Shorts player and gives interested viewers a one-tap route to your full content. Use it on every Short that comes from a longer video or a music release.</p>
<h2>5. Repurpose what already works</h2>
<p>Your best long videos already contain Shorts. Cut the strongest moment of each one into a vertical clip with its own hook, and link it back to the full video. For music, try the hook of the song, a behind-the-scenes moment, or a performance clip.</p>
<h2>6. Post consistently</h2>
<p>Each Short is another chance to be shown. A steady rhythm you can sustain beats bursts followed by silence. Batch-record several Shorts at once so you’re never starting from zero.</p>
<h2>7. Reply to comments and join conversations</h2>
<p>Answering comments, including with a reply Short where it fits, gives viewers a reason to come back and shows new viewers the channel is active.</p>
<h2>8. Watch the Shorts numbers</h2>
<p>YouTube Studio has metrics made for Shorts. Its help page on <a href="{ENGAGE}" rel="noopener">content reach and engagement</a> defines <b>Stayed to watch</b> as the percentage of times viewers stayed to watch past the initial seconds of a Short, and <b>Engaged views</b> as how many times they did so, not counting loops. The Shorts tab also shows how viewers find your Shorts: the Shorts feed, YouTube search, channel pages, browse features, external sources and others. In the traffic-source report described in <a href="{REACH}" rel="noopener">understand your video reach</a>, “Shorts” is traffic from the vertical Shorts player and “Sound pages” is traffic from the shared-audio page, which matters for music.</p>
<ul><li><b>Low “Stayed to watch”:</b> the hook is the problem. Rework the first second before you change anything else.</li><li><b>Good retention but few views:</b> keep posting in that style and give the Short time; this is the one worth boosting.</li><li><b>Views but few subscribers:</b> add a related video and make the series obvious; see the link in the section below.</li></ul>
<h2>9. How to boost a Short with the Promote button</h2>
<p>If you’ve seen “Promote” next to a Short and wondered what it does: YouTube’s <a href="{PROMOTE}" rel="noopener">Promote</a> tool turns your video or Short into a labelled ad, powered by Google Ads. According to YouTube’s help page you can start it on a computer from the three-dot menu of any of your videos, the Promote button on the watch page, or the Promotions tab under Content in YouTube Studio; on Android, from the video’s three-dot menu. The help page doesn’t list iPhone, so use a computer if you’re on iOS.</p>
<ol><li>Pick the Short that already has the best “Stayed to watch”.</li><li>Choose the goal: engagement and subscriptions, more views, or website clicks.</li><li>Choose who should see it: locations (for example the US, UK or Canada), languages, demographics and interests.</li><li>Give it a budget and a timeline; Promote then estimates engagements, views and impressions before you start.</li><li>Watch the live results in the Promotions tab, including follow-on views: organic views people make after seeing the promoted video.</li></ol>
<p>Three rules from the same help page are worth knowing: promotions don’t affect your channel’s or video’s organic performance; watch hours and subscribers gained through ad campaigns don’t count toward YouTube Partner Program thresholds; and promotions created in YouTube can only be managed in YouTube, not in Google Ads. If you need finer targeting or several campaigns, use Google Ads instead; <a href="/blog/youtube-promote-vs-google-ads.html">YouTube Promote vs Google Ads</a> compares the two, and the <a href="/blog/youtube-shorts-promotion-guide.html">organic vs paid Shorts guide</a> explains when paying makes sense. Costs are covered in <a href="/blog/youtube-promotion-cost.html">what YouTube promotion costs</a>.</p>
<h2>What to avoid</h2>
<p>Never buy views, use view exchanges or bots. YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a> bans them, and they can be removed. If a Short gets views but few subscribers, read <a href="/blog/shorts-views-but-no-subscribers.html">why Shorts views don’t turn into subscribers</a>.</p>
<h2>A simple weekly Shorts routine</h2>
<ul><li>Plan and batch-record a few Shorts with clear hooks</li><li>Publish on a steady schedule with search-friendly titles</li><li>Add a related video to each one</li><li>Check retention and swipe-away numbers after a few days</li><li>Put a small, real ad budget behind the Short that held viewers best</li></ul>''',
  faq=[("What is the best way to promote YouTube Shorts?", "Combine a strong first-second hook, search-friendly titles, a related video link to your long content and a steady posting rhythm. Then add real Shorts ads behind the Shorts that already hold viewers."),
       ("How long can a YouTube Short be in 2026?", "Up to three minutes, in a vertical or square format."),
       ("Can you advertise YouTube Shorts?", "Yes. Shorts can run as ads through YouTube’s Promote tool or Google Ads, shown to viewers with a Sponsored label."),
       ("What does “Promote” on a YouTube Short do?", "It turns the Short into a labelled ad. You pick a goal, the locations, languages and interests of the viewers you want, and a budget and timeline. YouTube says it doesn’t affect organic performance, and subscribers from it don’t count toward YPP."),
       ("How often should I post Shorts?", "As often as you can keep quality up. Consistency matters more than any specific number.")],
  cta=("Promote your Short", "Shorts ads through Google Ads, ad spend included, from $10.", "do-youtube-shorts-video-promotion", "See Shorts promotion on Fiverr")),

 dict(path="/blog/youtube-shorts-promotion-guide.html", short="Shorts: organic vs paid growth",
  title="Organic vs Paid Growth for YouTube Shorts: Compared",
  h1="Organic vs paid growth strategies for YouTube Shorts, compared",
  desc="Organic and paid growth strategies for YouTube Shorts compared side by side: speed, cost, targeting and results, plus when to promote a Short with ads.",
  answer="<b>Short answer:</b> start organically. Post Shorts regularly, hook viewers in the first seconds, link each Short to a related long video and learn from Analytics which ones people keep watching. Add paid promotion only to Shorts that already hold viewers, to reach more of the right audience (for example in the US, UK or Canada). Ads amplify a good Short; they can’t rescue one people swipe past.",
  published="2026-06-12", modified="2026-12-27", date_label="27 Dec 2026",
  body=f'''<h2>Organic vs paid Shorts growth: the difference</h2>
<p><b>Organic</b> growth means YouTube shows your Short in the Shorts feed, search, your channel page and other viewers’ recommendations because people watch it. It costs nothing but time, and it compounds: every Short that holds attention gives YouTube more reason to show your next one.</p>
<p><b>Paid</b> promotion means you pay for your Short to appear in the Shorts feed as a labelled ad, to people matching the targeting you choose, through <a href="{PROMOTE}" rel="noopener">YouTube Promote</a> in Studio or through Google Ads. It buys reach quickly and lets you pick countries and interests. It doesn’t buy interest: viewers still decide whether to watch, subscribe or swipe on.</p>
<p>The two work best together. Organic results tell you which Shorts are worth paying to push; paid reach puts those Shorts in front of new people who may then find the rest of your channel organically.</p>
<h2>Organic Shorts growth: what you control</h2>
<ul>
<li><b>The first seconds.</b> Viewers decide almost instantly in a swipe feed. Open on the most interesting moment, not an intro or a logo.</li>
<li><b>Length that fits the idea.</b> YouTube Help says vertical or square videos up to <a href="{SHORTS3}" rel="noopener">three minutes</a> uploaded since 15 October 2024 count as Shorts. Longer is allowed, not required; keep a Short only as long as it stays interesting.</li>
<li><b>Music rights.</b> The same help page says a Short over one minute with an active copyright claim is blocked globally, so it won’t be playable or recommended. For longer Shorts, use music you have rights to.</li>
<li><b>A path to more of your content.</b> In Studio you can <a href="{RELATED}" rel="noopener">add a related video</a> to a Short. YouTube shows it as a clickable link under your channel handle, so a viewer who liked the Short can go straight to the full video, song or episode.</li>
<li><b>Consistency.</b> One Short tells you little. A steady run of Shorts on the same theme shows you, and YouTube, what your channel is about.</li>
<li><b>Titles and thumbnails for long videos.</b> Shorts often send people to your long videos, so make those easy to click. YouTube’s <a href="{ABTEST}" rel="noopener">Test &amp; Compare</a> lets you A/B test titles and thumbnails on long-form videos.</li>
</ul>
<p>For more organic tactics, read <a href="/blog/how-to-promote-youtube-shorts-2026/">how to promote YouTube Shorts in 2026</a>, and if your Shorts get views but no subscribers, see <a href="/blog/shorts-views-but-no-subscribers.html">Shorts views but no subscribers</a>.</p>
<h2>When paid Shorts promotion is worth adding</h2>
<ul>
<li><b>The Short already performs.</b> If people watch it through and comment organically, paid reach will usually find more people like them.</li>
<li><b>You need a specific audience.</b> Organic reach goes wherever YouTube finds viewers. Paid targeting lets you choose countries such as the US, UK or Canada, a language, and interests that match your niche.</li>
<li><b>Timing matters.</b> A release, a launch or an event has a window. Ads can put a Short in front of people during that window instead of waiting for it to spread.</li>
</ul>
<p>Skip paid promotion when the Short isn’t holding organic viewers yet. Fix the hook or try a different idea first; it costs less than paying for people to swipe past.</p>
<h2>How to compare organic and paid results</h2>
<p>In YouTube Analytics, traffic sources separate paid from organic: ad views appear as YouTube advertising, while organic Shorts views come mostly from the Shorts feed. See <a href="/blog/youtube-ad-views-in-analytics.html">how ad views show in YouTube Analytics</a>. Compare:</p>
<ul>
<li>How long viewers from each source keep watching</li>
<li>Subscribers gained during and after the campaign</li>
<li>Whether organic Shorts views keep rising after the ads stop</li>
<li>How many viewers move on to your related long video</li>
</ul>
<h2>What to avoid</h2>
<p>Any “organic” package that guarantees an exact number of Shorts views, likes or subscribers for a tiny price. Real organic growth can’t be guaranteed, and YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a> bans artificial views, which can be removed. The same goes for view exchanges and sub-for-sub groups. Real promotion, organic or paid, puts your Short in front of real people and lets them decide. For a wider comparison of the two approaches, read <a href="/blog/youtube-ads-vs-organic-promotion.html">YouTube ads vs organic promotion</a>.</p>
<h2>Want help with either?</h2>
<p>For paid reach with ad spend included, see <a href="/services/youtube-shorts-promotion.html">YouTube Shorts promotion</a>. For discovery through niche playlists, suggested videos and web placements, see <a href="/services/organic-youtube-promotion.html">organic YouTube promotion</a>. Neither guarantees fixed numbers, and neither uses bots or exchanges.</p>''',
  faq=[("What does “Promote” mean on a YouTube Short?", "It turns the Short into a labelled ad. Promote in YouTube Studio creates an ad campaign billed through a linked Google Ads account, with the language, country, age, gender or interests, budget and end date you choose. The video must be public or unlisted and at least 10 seconds long, and subscribers and watch time from Promote don’t count toward YouTube Partner Program eligibility."),
       ("Is it better to grow YouTube Shorts organically or with paid ads?", "Start organically to learn which Shorts hold viewers, then add paid promotion to the ones that do. Organic growth is free and compounds; paid ads add reach and let you choose countries and interests, but can’t make people watch a Short they don’t find interesting."),
       ("How long can a YouTube Short be?", "YouTube Help says square or vertical videos up to three minutes uploaded on or after 15 October 2024 are categorised as Shorts. Shorts over one minute with an active copyright claim are blocked globally."),
       ("Do promoted Shorts look different from normal Shorts?", "They appear in the same Shorts feed but carry a sponsored label so viewers know it’s an ad. Viewers can still watch, like, subscribe or swipe on.")],
  cta=("Have a Short that already holds viewers?", "I promote Shorts to real viewers in your niche through Google Ads, ad spend included, from $10. No bots, exchanges or guaranteed numbers.", "do-youtube-shorts-video-promotion", "See Shorts promotion on Fiverr")),
]
