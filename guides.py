# -*- coding: utf-8 -*-
"""One practical guide per Fiverr gig (Dec 2026). Facts only; external links limited to verified official pages."""
from content import FAKE, PROMOTE, F

IDXREPORT = "https://support.google.com/webmasters/answer/7440203"
CWV = "https://developers.google.com/search/docs/appearance/core-web-vitals"
SNIPPET = "https://developers.google.com/search/docs/appearance/snippet"
HELPFUL = "https://developers.google.com/search/docs/fundamentals/creating-helpful-content"
AIOPT = "https://developers.google.com/search/docs/fundamentals/ai-optimization-guide"
GENCTRL = "https://developers.google.com/search/docs/fundamentals/gen-ai-controls"
OAIBOTS = "https://developers.openai.com/api/docs/bots"

D = dict(published="2026-12-02", modified="2026-12-02", date_label="2 Dec 2026")


def A(**k):
    k.update(D)
    return k


GUIDES = [
 A(gig="youtube-ads", path="/blog/first-1000-youtube-subscribers.html", short="First 1,000 YouTube subscribers",
   title="How to Get Your First 1,000 YouTube Subscribers (Without Bots)",
   h1="How to get your first 1,000 YouTube subscribers (without bots)",
   desc="A practical plan for your first 1,000 YouTube subscribers: pick a lane, package videos to be clicked, use Shorts and playlists, and add real ads the right way.",
   answer="<b>Short answer:</b> pick one audience, make videos that answer what they search for, package each one so it earns the click, connect videos with playlists and end screens, and use real ads to reach people who don’t know you yet. Never buy subscribers: they don’t watch, and YouTube removes fake engagement.",
   body=f'''<h2>1. Pick one lane for 10 videos</h2>
<p>New channels grow faster when every video serves the same viewer. If one video is gaming, the next is cooking and the next is a vlog, YouTube can’t tell who to show them to. Choose one audience and one promise, then make ten videos for it before you judge.</p>
<h2>2. Make videos people already search for</h2>
<p>Type your topic into YouTube search and note the autocomplete suggestions. Those are real questions. Put the exact phrase in your title and say it in the first seconds of the video.</p>
<h2>3. Earn the click</h2>
<ul><li>Title: specific, short, and honest about what the viewer gets.</li><li>Thumbnail: one idea, readable on a phone.</li><li>First 15 seconds: deliver what the title promised, no long intro.</li></ul>
<h2>4. Keep viewers on your channel</h2>
<p>Add end screens and cards pointing to your next best video, group videos into playlists, and add chapters to longer uploads. A viewer who watches two of your videos is far more likely to subscribe than one who watches one.</p>
<h2>5. Use Shorts as a doorway</h2>
<p>Cut the best moment of each long video into a Short and link the full video to it. Shorts reach people who have never seen you.</p>
<h2>6. Ask clearly, once</h2>
<p>A single, specific ask at the moment you’ve delivered value (“if this saved you an hour, subscribe for the next one”) works better than begging at the start.</p>
<h2>7. Add real ads, never bought subscribers</h2>
<p>Ads put your best video in front of new viewers who choose to watch. Bought subscribers break YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a> and can be removed. Note that YouTube says subscribers and watch hours from its <a href="{PROMOTE}" rel="noopener">Promote</a> tool don’t count toward YouTube Partner Program eligibility, so use ads to find your audience, then let your videos keep them.</p>''',
   faq=[("How long does it take to get 1,000 subscribers?", "It varies a lot by niche and upload rhythm. Consistent, focused uploads and strong packaging speed it up; there’s no fixed timeline."),
        ("Do subscribers from ads count for monetization?", "YouTube says subscribers and watch hours from Promote don’t count toward YouTube Partner Program eligibility."),
        ("Is it safe to buy subscribers?", "No. Bought subscribers break YouTube’s fake engagement policy, don’t watch your videos and can be removed.")],
   cta=("Put your best video in front of new viewers", "Real Google Ads to people in your niche, ad spend included.", "do-top-youtube-channel-promotion", "See video promotion on Fiverr")),

 A(gig="music", path="/blog/how-to-promote-music-video-youtube.html", short="Promote a music video",
   title="How to Promote a Music Video on YouTube in 2026 (Independent Artists)",
   h1="How to promote a music video on YouTube in 2026",
   desc="A release-week plan for independent artists: prepare the upload, use Premieres and Shorts, pitch real communities, and run music-fan targeted YouTube ads.",
   answer="<b>Short answer:</b> prepare the upload before release day, premiere it, cut Shorts from the hook, share it where your fans already are, and run ads targeted to fans of your genre during release week. Skip anything that promises guaranteed views.",
   body=f'''<h2>Before release day</h2>
<ul><li><b>Title:</b> Artist – Song (Official Music Video). Fans search exactly that.</li><li><b>Description:</b> streaming links, lyrics or credits, and your socials.</li><li><b>Thumbnail:</b> your face or the strongest frame, readable on a phone.</li><li><b>Playlist:</b> add it to an “Official videos” playlist so the next video plays.</li></ul>
<h2>Release day</h2>
<p>Schedule a Premiere so fans can wait in the live chat, and tell your mailing list, Instagram and TikTok an hour before. Pin a comment that asks a question about the song.</p>
<h2>Shorts from the hook</h2>
<p>Cut the hook or chorus into several Shorts with different first frames and link the full video. Shorts are how new listeners find you.</p>
<h2>Real communities, not spam</h2>
<p>Share in genre communities, Discord servers and playlists that welcome new music, and follow each community’s rules. Dropping links in strangers’ comments hurts you.</p>
<h2>Paid promotion to music fans</h2>
<p>Release week is when ads work hardest, because new viewers arrive while the song is fresh. Target fans of similar artists and your genre through Google Ads or YouTube <a href="{PROMOTE}" rel="noopener">Promote</a>. Avoid anyone selling guaranteed views: YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a> bans artificial plays and they can be removed.</p>
<h2>After release</h2>
<p>Check YouTube Analytics for where viewers drop off and which traffic sources work, then put more behind what’s working. Older songs can be promoted too.</p>''',
   faq=[("When should I promote a music video?", "Release week is ideal, but older videos can be promoted any time."),
        ("Can explicit music videos be promoted?", "It depends on ad policies; explicit content can limit where ads show or whether they run."),
        ("Is buying views for a music video safe?", "No. Artificial views break YouTube’s fake engagement policy and can be removed.")],
   cta=("Promote your release to music fans", "Google Ads targeted to music lovers, ad spend included, from $15.", "do-mega-youtube-video-promotion-to-music-lovers", "See music promotion on Fiverr")),

 A(gig="shorts", path="/blog/shorts-views-but-no-subscribers.html", short="Shorts views, no subscribers",
   title="Shorts Get Views but No Subscribers? Why and How to Fix It",
   h1="Why your YouTube Shorts get views but no subscribers",
   desc="Shorts getting views but no subscribers? The real reasons: no clear channel promise, no path to more content, weak endings. Fixes you can apply today.",
   answer="<b>Short answer:</b> viewers subscribe when they expect more of the same. Give your Shorts a consistent series, a recognisable format, an ending that points to the next video, and a linked long video that shows what your channel is about.",
   body='''<h2>Reason 1: random topics</h2>
<p>If each Short is about something different, viewers enjoy one and move on. Pick 2–3 recurring series with the same format and name, so a viewer knows what the next one will be.</p>
<h2>Reason 2: no reason to stay</h2>
<p>Viewers subscribe after they see a second piece of content they like. Link a related long video to every Short and make sure your channel page shows your best series first.</p>
<h2>Reason 3: the ending just stops</h2>
<p>End with a reason to follow: “Part 2 tomorrow”, “I test one of these every week”. Don’t beg; tell them what they’ll get.</p>
<h2>Reason 4: the channel page doesn’t match</h2>
<p>When someone taps your name, the banner, name and first videos should make your promise obvious in two seconds.</p>
<h2>Reason 5: reaching the wrong people</h2>
<p>A Short can go wide to viewers who will never care about your niche. Topic-specific hooks and on-screen text help the right viewers find you. Ads targeted to your niche can also seed the right audience.</p>
<h2>What to check in Analytics</h2>
<ul><li>Subscribers gained per Short: which series converts?</li><li>Whether viewers chose to keep watching or swiped away</li><li>Traffic from Shorts to your long videos</li></ul>
<p>Make more of the series that converts and drop the rest. Related: <a href="/blog/how-to-promote-youtube-shorts-2026/">how to promote Shorts in 2026</a>.</p>''',
   faq=[("Is it normal for Shorts to get views but few subscribers?", "Yes. Shorts are watched quickly in a feed; subscribing takes a clear reason to come back."),
        ("Should I stop making Shorts?", "No. Make them part of a consistent series and connect them to your long videos.")],
   cta=("Get your Shorts in front of your niche", "Shorts ads through Google Ads, ad spend included, from $10.", "do-youtube-shorts-video-promotion", "See Shorts promotion on Fiverr")),

 A(gig="podcast", path="/blog/grow-video-podcast-on-youtube.html", short="Grow a podcast on YouTube",
   title="How to Grow a Video Podcast on YouTube: A Practical Guide",
   h1="How to grow a video podcast on YouTube",
   desc="How to grow a podcast on YouTube: set it up as a podcast, title episodes for search, publish clips and Shorts, add chapters, and promote your best episodes.",
   answer="<b>Short answer:</b> set your show up as a podcast playlist, title each episode around what it’s about rather than the episode number, publish clips and Shorts from every episode, add chapters, and promote the episodes that already keep people watching.",
   body='''<h2>Set it up as a podcast</h2>
<p>In YouTube Studio you can mark a playlist as a podcast, which helps YouTube treat your episodes as a show. Keep every full episode in that playlist.</p>
<h2>Title the topic, not the number</h2>
<p>“Episode 47” tells a new viewer nothing. Lead with the topic or the guest and the promise, and keep the episode number at the end if you want it.</p>
<h2>Chapters</h2>
<p>Add timestamps in the description so viewers can jump to the parts they care about. Chapters also make long episodes easier to browse.</p>
<h2>Clips and Shorts from every episode</h2>
<p>Each episode has a few moments that stand on their own. Publish them as clips and Shorts linked to the full episode. This is how new listeners find the show.</p>
<h2>Thumbnails that look like a show</h2>
<p>Use a consistent layout with the guest or topic large and readable, so returning viewers recognise your show instantly.</p>
<h2>Guests bring audiences</h2>
<p>Send guests their clips and ask them to share. Their audience already trusts them.</p>
<h2>Promote your best episodes</h2>
<p>Look at which episodes hold viewers longest and promote those first, targeted by the episode’s topic and audience interests; <a href="/services/youtube-podcast-promotion.html">YouTube podcast promotion with topic-targeted Google Ads</a> does this for one episode. Related: <a href="/blog/youtube-promote-vs-google-ads.html">YouTube Promote vs Google Ads</a>.</p>''',
   faq=[("Should I post full episodes or clips?", "Both. Full episodes build loyal listeners; clips and Shorts bring new ones."),
        ("Which episodes should I promote?", "The ones that already keep viewers watching longest.")],
   cta=("Promote your best episode", "Targeted Google Ads by episode topic, from $10.", "promote-your-youtube-podcast-videos-to-relevant-audiences", "See podcast promotion on Fiverr")),

 A(gig="multi", path="/blog/promote-album-or-video-series-youtube.html", short="Promote an album or series",
   title="How to Promote an Album, EP or Video Series on YouTube",
   h1="How to promote an album, EP or video series on YouTube",
   desc="Releasing several videos at once? How to structure the playlist, order the releases, pick which videos to promote, and split a budget across them.",
   answer="<b>Short answer:</b> put everything in one playlist, release in a deliberate order, lead with your strongest video, give each video its own targeting, and move budget towards the videos viewers actually finish.",
   body='''<h2>One playlist, one story</h2>
<p>Create a playlist for the album or series in the order you want people to watch. When one video ends, the next plays, so a viewer who finds one finds them all.</p>
<h2>Lead with your strongest video</h2>
<p>Your first impression decides whether people explore the rest. Release or promote the most immediate track or episode first.</p>
<h2>Staggered or all at once?</h2>
<ul><li><b>Staggered</b> (one a week) gives each video its own moment and gives you reasons to post.</li><li><b>All at once</b> suits binge-able series and album visualisers.</li></ul>
<h2>Different targeting for each video</h2>
<p>A ballad and a club track don’t have the same audience; neither do a beginner tutorial and an advanced one. Give each video its own interests and topics instead of one broad campaign. If you want this handled for you, <a href="/services/promote-multiple-youtube-videos.html">promote multiple YouTube videos at once</a> with a separate campaign per video.</p>
<h2>Follow the data</h2>
<p>After a few days, compare watch time and engagement across videos and shift budget to the ones that keep viewers watching.</p>
<h2>Link everything together</h2>
<p>End screens, pinned comments and descriptions should point to the next video in the set. Related: <a href="/blog/how-to-promote-music-video-youtube.html">how to promote a music video</a>.</p>''',
   faq=[("Should I promote every video in a series?", "Start with all of them, then move budget to the ones viewers finish."),
        ("Is it better to release an album all at once?", "Both work. Staggered releases give each video its own moment; all at once suits binge-watching.")],
   cta=("Promote 2, 3 or 5 videos in one order", "A Google Ads campaign for each video, from $30.", "promote-multiple-youtube-videos-with-google-ads", "See multi-video promotion on Fiverr")),

 A(gig="niche-targeted", path="/blog/get-us-viewers-on-youtube.html", short="Get US viewers on YouTube",
   title="How to Target a US Audience on YouTube (8 Ways)",
   h1="How to get a US audience on YouTube, even from outside the US",
   desc="How to target and attract a US audience on YouTube from any country: check Top geographies, use US wording, post when Americans watch, run US-only ads.",
   answer="<b>Short answer:</b> check your US share in YouTube Analytics (Audience, then Top geographies), make videos around topics and American English wording US viewers search for, add accurate English captions, publish when the US is online, and use ads set to the United States only. You can do all of this from any country; expect US-targeted ads to cost more than worldwide ones.",
   body='''<h2>Speak to a US viewer</h2>
<p>Use the words US viewers type: US spelling, US examples, dollars, US brands and places where they fit. Check YouTube autocomplete for the phrasing people use.</p>
<h2>Publish when the US is awake</h2>
<p>Look at the “When your viewers are on YouTube” card in YouTube Analytics. If you’re in Europe or Asia, that often means scheduling uploads for your evening or night.</p>
<h2>Check where your viewers come from</h2>
<p>YouTube Analytics shows viewers by country. If the US share is low, your topics, language or timing may be aimed elsewhere.</p>
<h2>Use country targeting in ads</h2>
<p>Both YouTube Promote and Google Ads let you choose locations. Setting the campaign to the United States only means every ad view comes from a US viewer.</p>
<h2>Why US promotion costs more</h2>
<p>More advertisers compete for US audiences, so each impression or view usually costs more than in a worldwide campaign. That’s why US-only packages are priced higher than worldwide ones.</p>
<h2>Avoid “US views” that aren’t real</h2>
<p>Cheap services promising thousands of US views are rarely real ads. Read <a href="/blog/is-youtube-promotion-safe.html">how to tell real promotion from fake views</a>.</p>''',
   faq=[("Why do creators want US viewers?", "Many creators’ target customers or fans are in the US, and advertisers value US audiences highly."),
        ("Can I target the UK or Canada instead?", "Yes. Ad tools let you choose any country; message for a custom offer on Fiverr.")],
   cta=("Get your video seen in the US", "Google Ads shown only to US viewers, ad spend included, from $125.", "do-targeted-countries-youtube-promotion", "See USA promotion on Fiverr")),

 A(gig="organic", path="/blog/organic-youtube-promotion-what-works.html", short="Organic YouTube promotion",
   title="Real Organic YouTube Promotion: What Works in 2027",
   h1="Real organic YouTube promotion: what works without ads",
   desc="Real organic YouTube promotion: 8 ways to get viewers without ads, how to vet an organic YouTube promotion service before you pay, and how to check the traffic in Analytics.",
   answer="<b>Short answer:</b> organic YouTube promotion means real people choosing your video without a paid ad. What works: search-friendly titles, a strong thumbnail and opening, playlists and end screens, Shorts that point to the full video, collaborations, and sharing where your audience already is. Real organic promotion shows up in YouTube Analytics as named traffic sources; bots and view exchanges break YouTube’s rules.",
   body='''<p>Organic YouTube promotion means getting real viewers to choose your video without paying for ads: through YouTube search, the home feed, suggested videos, Shorts, playlists, collaborations and the places your audience already spends time. It is slower than ads, but the work keeps paying off for as long as the video is live. This guide covers what works, how to tell real organic promotion from fake, and how to check the results yourself.</p>
<h2>How viewers find a video without ads</h2>
<p>Open any video in YouTube Studio, select <b>Insights</b> and then the <b>Reach</b> tab. YouTube’s help page on <a href="{REACH}" rel="noopener">understanding your video reach</a> lists what you will see there: how viewers found the video (traffic source types), the external sites and apps that sent viewers, the videos that suggested yours, the playlists that featured it, the YouTube search terms people used, and how thumbnail impressions turned into views and watch time. Every organic method below feeds one of these sources, so this tab is how you see what is working.</p>
<h2>1. Search-friendly titles and descriptions</h2>
<p>Use the words people actually search in the title and the first lines of the description, and add chapters to longer videos. For music, include the artist and song name exactly as fans would type them. Then check the <b>YouTube search terms</b> report after a week or two: it shows the exact terms that brought viewers, which tells you how to title the next video. Our guide to <a href="/blog/youtube-video-title-for-search.html">writing a YouTube title for search</a> goes step by step.</p>
<h2>2. Thumbnails and the first 30 seconds</h2>
<p>Organic reach depends on people clicking and then staying. The <b>Impressions and how they led to watch time</b> report shows both halves: how often your thumbnail was shown, how often it was clicked, and how much watching followed. A clear thumbnail with one focal point, and an opening that delivers what the title promised, matter more than any outside trick. See <a href="/blog/youtube-thumbnail-and-hook-before-ads.html">the thumbnail and hook checklist</a>.</p>
<h2>3. Playlists, end screens and cards</h2>
<p>Group related videos into playlists and point every video to the next one with an end screen. A viewer who finishes one video and starts another is worth more than a new click, because it shows the channel can hold attention. The <b>Playlists featuring this video</b> report shows which playlists send viewers. For setup details, see <a href="/blog/youtube-chapters-end-screens-after-ads.html">chapters, end screens and cards</a>.</p>
<h2>4. Shorts as trailers</h2>
<p>A Short with the best moment, linked to the full video, reaches people outside your subscribers. Make the Short work on its own, then give viewers a reason to watch the long version. Read the <a href="/blog/youtube-shorts-promotion-guide.html">YouTube Shorts promotion guide</a> for the organic and paid options side by side, and <a href="/blog/shorts-views-but-no-subscribers.html">Shorts views but no subscribers</a> if Shorts get views but the channel isn’t growing.</p>
<h2>5. Collaborations</h2>
<p>Appear in other creators’ videos or invite them into yours. Their audience already trusts them, so the introduction does the selling. In YouTube Analytics, the <b>Audience</b> tab’s “Channels your audience watches” report is a good place to find creators whose viewers overlap with yours.</p>
<h2>6. Communities, embeds and your own channels</h2>
<p>Share in forums, Discord servers and groups where your topic is welcome, with something useful, not just a link. Embed videos in your own blog posts and newsletter, and pin your newest video on your other social profiles. These visits show up under <b>External sites or app</b>, so you can see which places actually send viewers who stay.</p>
<h2>7. Niche playlists and curators</h2>
<p>For music and topic channels, getting a video into genuine, actively watched playlists and roundups puts it in front of people who already like that style. Choose curators whose audience is real and relevant, and never pay for guaranteed numbers.</p>
<h2>8. Timing your release</h2>
<p>Tell your existing audience before a release, use a Premiere or a scheduled upload, and be around to answer comments in the first hours. Early engagement from people who chose to watch is a good start. See <a href="/blog/youtube-premiere-music-video-release.html">how to use a YouTube Premiere</a>.</p>
<h2>Real organic promotion vs fake “organic” services</h2>
<p>Many services call themselves “organic” but send views from bots, view exchanges, sub-for-sub groups or hidden autoplaying players. YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a> bans views from people who didn’t choose to watch, and it says plainly that if you hire someone to promote your channel, their decisions may affect your channel: methods that break the policy can lead to content removal or a channel takedown, whether you used them or someone you hired did. Before you pay anyone, ask which methods they use and whether you will be able to see the traffic in your own Reach reports. Be wary of guaranteed numbers, very low prices for large view counts, and views that arrive with almost no watch time. For a full checklist, read <a href="/blog/is-youtube-promotion-safe.html">is YouTube promotion safe?</a></p>
<h2>How to vet an organic YouTube promotion service</h2>
<p>If you pay someone for organic video promotion, you are paying for placement in front of real people, never for a number. Ask these questions before you order, on Fiverr or anywhere else:</p>
<ul>
<li><b>Which methods, exactly?</b> A real service names them: website embeds, niche playlists, suggested-video placements, social posts or communities. “Secret network” or “organic traffic from our system” is not an answer.</li>
<li><b>Where will I see it?</b> Each real method has a row in the video’s <b>Reach</b> tab: embeds and social posts appear under <b>External</b> with the site or app named, playlists under <b>Playlists featuring this video</b>. Ask which rows you should watch.</li>
<li><b>Is a number guaranteed?</b> A fixed count of views or subscribers for a fixed price is what YouTube’s fake engagement policy describes. Honest sellers say results depend on the video.</li>
<li><b>What watch time should I expect?</b> Real viewers watch for a while and some drop off; views with almost no watch time are a warning sign.</li>
<li><b>Will you need my login?</b> Organic promotion only needs the video link. Never share your Google account password.</li>
</ul>
<p>For the same reason, I describe my own <a href="/services/organic-youtube-promotion.html">organic YouTube promotion</a> by its methods (web embedding, content-related playlists, suggested and related video placements), with no fixed or guaranteed views or subscribers; packages are $20, $55 and $115 on Fiverr. If you want to grow a whole channel rather than one video, start with <a href="/blog/promote-youtube-channel-free.html">how to promote your YouTube channel for free</a>.</p>
<h2>When to add ads</h2>
<p>If you need results this week, real ads are faster. Many channels do both: organic work for long-term discovery and a small ad budget on the videos that already hold viewers. See <a href="/blog/youtube-ads-vs-organic-promotion.html">YouTube ads vs organic promotion</a>, or <a href="/services/organic-youtube-promotion.html">organic YouTube promotion through niche playlists and website embeds</a> if you want help with discovery.</p>'''.replace("{FAKE}", FAKE).replace("{REACH}", "https://support.google.com/youtube/answer/9314355"),
   faq=[("What is organic YouTube promotion?", "Getting real viewers to choose your video without paying for ads, through search, suggested videos, Shorts, playlists, collaborations, communities and your own website."),
        ("How can I tell if organic promotion is real?", "In YouTube Studio, open the video’s Insights and the Reach tab. Real promotion shows up as named traffic sources (search terms, suggested videos, playlists, external sites) with real watch time. Views with almost no watch time from sources you can’t identify are a warning sign."),
        ("Can a YouTube video grow without ads?", "Yes, through search, suggested videos, Shorts and collaborations, but it’s usually slower than ads."),
        ("Are view exchanges allowed?", "No. YouTube’s fake engagement policy bans views from people who didn’t choose to watch, and it applies even if someone you hired used those methods."),
        ("Are organic YouTube promotion services legit?", "Some are. A legit service names its methods (embeds, playlists, social posts), needs only your video link, promises no fixed numbers, and its traffic shows up as named sources in your video’s Reach tab. A service that guarantees a number of views or subscribers for a price is describing what YouTube’s fake engagement policy bans.")],
   cta=("Want help with discovery?", "Promotion through niche-related playlists and placements, no fixed numbers.", "promote-your-youtube-video-in-usa-and-canada", "See organic promotion on Fiverr")),

 A(gig="google-ads", path="/blog/youtube-ads-campaign-checklist.html", short="YouTube ad campaign checklist",
   title="How to Set Up a YouTube Ad Campaign in Google Ads: Beginner Checklist",
   h1="How to set up a YouTube ad campaign in Google Ads: a beginner checklist",
   desc="A step-by-step checklist for your first YouTube video campaign in Google Ads: goal, video choice, audiences, locations, budget, bidding and what to check after launch.",
   answer="<b>Short answer:</b> pick one goal, choose a video with a strong first five seconds, target a specific audience and country, start with a modest daily budget, and review placements and results after a few days before scaling.",
   body='''<h2>Before you start</h2>
<ul><li>A Google Ads account with billing set up, linked to your YouTube channel</li><li>One clear goal: views, subscribers, website visits or sales</li><li>A video that meets Google’s ad policies</li></ul>
<h2>Choose the right video</h2>
<p>The ad is only as good as its opening. Pick a video whose first five seconds show the payoff, because viewers can skip.</p>
<h2>Audience</h2>
<p>Start specific: interests, topics or audiences that match your content. Broad targeting can spend fast on people who will never care.</p>
<h2>Locations and language</h2>
<p>Set the countries you actually want (for example the US, UK or Canada) and the language of your video.</p>
<h2>Budget and bidding</h2>
<p>Begin with a daily budget you’re comfortable testing for a week. Let the campaign gather data before changing it daily.</p>
<h2>After launch: what to check</h2>
<ul><li>Where the ad showed, and whether any placements look irrelevant</li><li>View rate and cost per view by audience</li><li>Watch time and subscribers in YouTube Analytics</li></ul>
<p>Pause what doesn’t work, add budget to what does. If you’d rather not do this yourself, see <a href="/services/google-ads-for-youtube.html">Google Ads setup for YouTube</a>. Related: <a href="/blog/youtube-promote-vs-google-ads.html">Promote vs Google Ads</a>.</p>''',
   faq=[("How much should I spend on my first YouTube campaign?", "A modest daily budget you can sustain for a week of testing; then scale what works."),
        ("Do I need to link my channel to Google Ads?", "Linking lets you use your channel’s videos easily and see more data in both places.")],
   cta=("Want it built properly in your own account?", "Video campaign setup and management in your Google Ads, from $155.", "set-up-google-ads-for-your-youtube-videos", "See Google Ads setup on Fiverr")),

 A(gig="search-ads", path="/blog/google-search-ads-small-business-checklist.html", short="Google Search Ads checklist",
   title="Google Search Ads for Small Businesses: A Setup Checklist",
   h1="Google Search Ads for small businesses: a setup checklist",
   desc="Set up Google Search Ads that don’t waste money: intent keywords, match types, negative keywords, location settings, ad copy, landing pages and conversion tracking.",
   answer="<b>Short answer:</b> target buying-intent keywords, control them with match types and negative keywords, set the right locations, write ads that match the search, send clicks to a relevant page, and track conversions before you scale.",
   body='''<h2>1. Start with buying intent</h2>
<p>“Emergency plumber near me” and “plumber prices” signal someone ready to buy. “How to fix a tap” mostly doesn’t. Build your first campaign around high-intent searches.</p>
<h2>2. Match types</h2>
<p>Google Ads offers broad, phrase and exact match. Tighter matching gives more control while you learn which searches convert.</p>
<h2>3. Negative keywords</h2>
<p>Add words you never want to pay for, such as “free”, “jobs” or “DIY” if they don’t fit. Check the search terms report every week and add new negatives.</p>
<h2>4. Location settings</h2>
<p>Target where your customers are and check the location options so ads reach people located in your area, not just people interested in it.</p>
<h2>5. Ads that mirror the search</h2>
<p>Repeat the searcher’s words in the headline, state your offer and give a reason to choose you. Use relevant assets such as call and sitelinks.</p>
<h2>6. A landing page that matches</h2>
<p>Send the click to the page about that exact service, with a clear way to call or enquire.</p>
<h2>7. Conversion tracking first</h2>
<p>Without tracking you’re guessing. Set up calls, forms or purchases as conversions before increasing budget. See <a href="/blog/check-google-ads-conversion-tracking.html">how to check your tracking works</a>.</p>
<p>Prefer to have it built for you? My <a href="/services/google-search-ads.html">Google Search Ads setup and management service</a> covers keyword research, match types, negative keywords and ad copy in your own account.</p>''',
   faq=[("Which match type should I start with?", "Phrase or exact match give more control while you learn which searches convert."),
        ("How often should I add negative keywords?", "Check the search terms report at least weekly in the first months.")],
   cta=("Get a search campaign built right", "Keyword research, ad copy and setup, from $105.", "setup-google-search-ads-adwords-ppc-campaigns", "See Search Ads setup on Fiverr")),

 A(gig="tracking", path="/blog/check-google-ads-conversion-tracking.html", short="Check conversion tracking",
   title="How to Check If Your Google Ads Conversion Tracking Is Working",
   h1="How to check if your Google Ads conversion tracking is working",
   desc="Signs your Google Ads conversion tracking is broken, and how to test it: conversion status, Tag Assistant, test conversions, duplicates and GA4 key events.",
   answer="<b>Short answer:</b> check each conversion action’s status in Google Ads, run a real test (submit your own form or a test purchase), confirm the tag fires once with Google Tag Assistant, and compare counts with your own records and GA4.",
   body='''<h2>Warning signs</h2>
<ul><li>Zero conversions while you know leads or sales came in</li><li>More conversions than real orders (often double counting)</li><li>A conversion action showing an inactive or “no recent conversions” status</li></ul>
<h2>Step 1: check the status in Google Ads</h2>
<p>Open the conversions list in Google Ads and look at each action’s status and the last time it recorded a conversion.</p>
<h2>Step 2: do a real test</h2>
<p>Submit your own contact form, click your phone number on mobile, or place a test order. Note the time.</p>
<h2>Step 3: watch the tag fire</h2>
<p>Use Google Tag Assistant (or Tag Manager’s preview mode) while you test. The conversion tag should fire once, on the right page or event.</p>
<h2>Step 4: look for duplicates</h2>
<p>If the same action is tracked by both a hard-coded tag and Tag Manager, or by a Google Ads tag and an imported GA4 key event, you may be counting twice. Decide on one source for each action.</p>
<h2>Step 5: compare with reality</h2>
<p>Match a week of conversions against your inbox, CRM or order list. Small differences are normal; big gaps aren’t.</p>
<p>Accurate tracking is what lets campaigns optimise. Related: <a href="/blog/google-search-ads-small-business-checklist.html">Search Ads setup checklist</a>.</p>''',
   faq=[("Why are my Google Ads conversions doubled?", "Often the same action is tracked twice, for example a direct tag plus an imported GA4 key event."),
        ("How long until a test conversion shows?", "Conversions can take hours to appear in reports; check Tag Assistant for an immediate confirmation that the tag fired.")],
   cta=("Get tracking set up or fixed", "Google Ads conversions with GTM and GA4, tested, from $55.", "set-up-or-fix-google-ads-conversion-tracking-with-gtm", "See tracking setup on Fiverr")),

 A(gig="consulting", path="/blog/learn-google-ads-or-hire.html", short="Learn Google Ads or hire?",
   title="Should You Learn Google Ads Yourself or Hire Someone?",
   h1="Should you learn Google Ads yourself or hire someone?",
   desc="DIY, hire, or learn with a coach? An honest comparison of the time, cost and risk of running Google Ads yourself versus hiring a specialist.",
   answer="<b>Short answer:</b> learn it yourself if you have time and a small, simple account; hire if your time is worth more or the budget is large; or do both with coaching, so you learn on your own account with someone experienced beside you.",
   body='''<h2>Doing it yourself</h2>
<ul><li><b>Good:</b> no fees, you understand your account, full control.</li><li><b>Hard:</b> a learning curve, mistakes cost real ad spend, and it takes ongoing time.</li></ul>
<h2>Hiring a specialist</h2>
<ul><li><b>Good:</b> experience from many accounts, faster set-up, fewer expensive mistakes.</li><li><b>Hard:</b> fees, and you need to trust and check their work.</li></ul>
<h2>Learning with a coach</h2>
<p>A middle path: live sessions on your own account, where a specialist explains each decision while you build. You end up with a working campaign and the skills to manage it.</p>
<h2>Questions to decide</h2>
<ul><li>How many hours a week can you give it, every week?</li><li>How big is the monthly budget? Bigger budgets make mistakes more expensive.</li><li>Do you want to own the skill long-term?</li></ul>
<h2>Whichever you choose</h2>
<p>Keep the account in your own name, set up conversion tracking first, and review results weekly. Related: <a href="/blog/youtube-ads-campaign-checklist.html">YouTube campaign checklist</a>.</p>''',
   faq=[("Is Google Ads hard to learn?", "The basics are learnable; the hard part is avoiding costly mistakes while you learn."),
        ("Should the ads account be in my name?", "Yes. Keep ownership of your account and data, even when someone manages it.")],
   cta=("Learn on your own account", "One-to-one Google and YouTube ads coaching, from $30.", "teach-google-ads-youtube-video-ads-one-to-one", "See coaching on Fiverr")),

 A(gig="meta-ads", path="/blog/facebook-instagram-ads-not-converting.html", short="Meta ads not converting",
   title="Why Your Facebook and Instagram Ads Aren’t Converting: 9 Things to Check",
   h1="Why your Facebook and Instagram ads aren’t converting: 9 things to check",
   desc="Getting clicks but no sales from Meta ads? Check the objective, tracking, audience, creative, offer, landing page, frequency, budget and the learning phase.",
   answer="<b>Short answer:</b> most non-converting Meta campaigns have a mismatch: the wrong objective, broken tracking, an offer people don’t want, a landing page that doesn’t match the ad, or creative that stops the scroll but doesn’t sell. Check these in order.",
   body='''<h2>1. The objective</h2>
<p>If you chose traffic or engagement, Meta finds people who click or like, not people who buy. Meta’s help page on <a href="https://www.facebook.com/business/help/1438417719786914" rel="noopener">choosing an ad objective</a> lists six objectives (Awareness, Traffic, Engagement, Leads, App promotion and Sales) and says Sales finds people likely to purchase. For sales or leads, choose that objective and set the conversion location to where the action happens, such as your website.</p>
<h2>2. Tracking</h2>
<p>Make sure the Meta Pixel (and ideally the Conversions API) records your purchases or leads. Without signals, optimisation can’t work.</p>
<h2>3. The audience</h2>
<p>Too narrow and costs rise; too broad without good signals and results drift. Test a broad audience against your best interest audience.</p>
<h2>4. The first three seconds</h2>
<p>People scroll fast. Show the product or the problem immediately.</p>
<h2>5. The offer</h2>
<p>A great ad can’t fix an offer people don’t want. Is the price, guarantee or bonus compelling?</p>
<h2>6. The landing page</h2>
<p>It must match the ad’s promise, load fast on mobile and make buying easy.</p>
<h2>7. Frequency</h2>
<p>If the same people see the same ad too often, results fall. Refresh creative regularly.</p>
<h2>8. Budget and patience</h2>
<p>Changing campaigns every day resets learning. Give tests enough time and budget to read.</p>
<h2>9. Retargeting</h2>
<p>Many buyers need a second touch. Retarget site visitors and video viewers with a reason to come back.</p>
<p>If you would rather have someone build or fix the campaign, see <a href="/services/facebook-instagram-ads.html">Facebook and Instagram ads setup and management</a>, run in your own Ads Manager.</p>''',
   faq=[("Why do my Meta ads get clicks but no sales?", "Usually an objective, tracking, offer or landing-page mismatch. Check those first."),
        ("Do I need the Conversions API?", "It’s recommended alongside the Pixel to send more reliable conversion signals.")],
   cta=("Get your Meta ads fixed or built", "Facebook and Instagram campaigns for leads and sales, from $105.", "set-up-and-manage-facebook-and-instagram-ads", "See Meta ads on Fiverr")),

 A(gig="tiktok-ads", path="/blog/tiktok-ads-for-small-business.html", short="TikTok ads for small business",
   title="TikTok Ads for Small Businesses: How to Start (Spark Ads Explained)",
   h1="TikTok ads for small businesses: how to start",
   desc="A starter guide to TikTok ads: pick the objective, make native-looking creative, use Spark Ads to boost organic posts, set up tracking and test before scaling.",
   answer="<b>Short answer:</b> choose one objective, make ads that look like TikTok posts rather than commercials, boost your best organic posts as Spark Ads, install tracking for website goals, and test a few creatives before scaling.",
   body='''<h2>Pick one objective</h2>
<p>Views, followers, website visits, leads or sales: TikTok optimises for what you choose, so pick the result you actually want.</p>
<h2>Make it look native</h2>
<p>Vertical video, a hook in the first second, real people or real product use, captions on screen and sound that fits. Polished TV-style ads often get skipped.</p>
<h2>Spark Ads</h2>
<p>Spark Ads let you promote an existing organic TikTok post, from your own account or a creator’s with their permission. Likes and comments stay on the original post, which builds social proof.</p>
<h2>Tracking</h2>
<p>For website goals, install the TikTok Pixel (or events API) so TikTok can see conversions and optimise for them.</p>
<h2>Test before scaling</h2>
<p>Run 3–5 creatives with different hooks, keep the winners, refresh regularly. Creative is usually the biggest lever on TikTok.</p>
<h2>Budget</h2>
<p>Start with an amount you can let run for a week, then scale what works. If you’d rather not build it yourself, see <a href="/services/tiktok-ads.html">TikTok ads setup and management in your own Ads Manager</a>. Related: <a href="/blog/facebook-instagram-ads-not-converting.html">why Meta ads don’t convert</a>.</p>''',
   faq=[("What are TikTok Spark Ads?", "Ads that promote an existing organic TikTok post, yours or a creator’s with permission."),
        ("Do I need the TikTok Pixel?", "For website goals like leads or sales, yes, so TikTok can measure and optimise.")],
   cta=("Get your TikTok ads set up", "Targeted TikTok campaigns with testing and reporting, from $65.", "set-up-and-manage-targeted-tiktok-ads-campaigns", "See TikTok ads on Fiverr")),

 A(gig="fb-page", path="/blog/facebook-business-page-checklist.html", short="Facebook business page checklist",
   title="Facebook Business Page Setup Checklist (Make It Look Trustworthy)",
   h1="Facebook business page setup checklist",
   desc="A checklist for a Facebook business page customers trust: name and username, category, profile and cover images, contact details, action button, about, hours and posts.",
   answer="<b>Short answer:</b> use your real business name and a matching username, the right category, clear profile and cover images, complete contact details and hours, an action button, a short about section, and a few useful posts before you advertise.",
   body='''<h2>The basics</h2>
<ul><li><b>Name:</b> your real business name, no keyword stuffing.</li><li><b>Username:</b> a short, matching handle for an easy link.</li><li><b>Category:</b> the closest match to what you do.</li></ul>
<h2>Images</h2>
<ul><li><b>Profile picture:</b> your logo, readable when tiny.</li><li><b>Cover:</b> what you do or your current offer, without key text near the edges.</li></ul>
<h2>Contact and details</h2>
<p>Website, phone, email, address (if customers visit) and opening hours. Incomplete pages look abandoned.</p>
<h2>The action button</h2>
<p>Choose the action you want: book, call, message or shop.</p>
<h2>About section</h2>
<p>Two or three sentences on who you help and how, in plain words.</p>
<h2>Content before ads</h2>
<p>Post a few useful updates and pin your best one, so new visitors see an active business.</p>
<h2>Link it to your other channels</h2>
<p>Connect Instagram and add the page link to your website and Google Business Profile. Ready to advertise? See <a href="/blog/facebook-instagram-ads-not-converting.html">Meta ads: 9 things to check</a>.</p>
<p>Prefer to have it done for you? My <a href="/services/facebook-business-page-setup.html">Facebook business page setup and optimization service</a> covers every item on this checklist, following the steps in Meta’s <a href="https://www.facebook.com/help/104002523024878" rel="noopener">Create a Facebook Page</a> help article.</p>''',
   faq=[("Should I use a personal profile for my business?", "No. A business Page is built for businesses and is required for running ads."),
        ("What should my Facebook cover photo show?", "What you do or your current offer, with key text away from the edges.")],
   cta=("Get a professional page set up", "Complete, optimised Facebook business page, from $55.", "create-a-professional-facebook-business-page", "See page setup on Fiverr")),

 dict(gig="seo-audit", path="/blog/what-seo-audit-should-cover.html", short="Website audit checklist 2026",
   title="Website Audit Checklist 2026: SEO and AI Search",
   h1="Website audit checklist for 2026: what an SEO audit should cover, including AI search",
   desc="A 2026 website audit checklist: indexing, Core Web Vitals (2.5 s / 200 ms / 0.1), titles, internal links, structured data, content quality, links and AI search (AI Overviews, ChatGPT search). Based on Google documentation.",
   answer="<b>Short answer:</b> a 2026 website audit checks, in order: can search engines crawl and index the pages that matter; are the pages fast and stable (Core Web Vitals); does each page target one clear search with a title that earns the click; do pages link to each other sensibly; is the content original, accurate and clearly authored; and can AI search features (Google AI Overviews, ChatGPT search) reach and quote it. Google says optimising for its AI features is still SEO, so the same fundamentals apply. A good audit ends with fixes ranked by impact.",
   published="2026-12-02", modified="2026-12-18", date_label="18 Dec 2026",
   body=f'''<h2>How to use this checklist</h2>
<p>Work through the sections in order. There is no point polishing titles on pages Google hasn’t indexed, and no point chasing links to a slow page. For each item, write down what you found, why it matters and how much effort the fix takes. That list, sorted by impact, is your audit.</p>
<h2>1. Indexing: are the right pages in Google?</h2>
<p>Open the <a href="{IDXREPORT}" rel="noopener">Page indexing report</a> in Search Console and check the reasons pages are not indexed. Google’s own advice is that “not indexed” is not necessarily bad: examine the reason first.</p>
<ul>
<li><b>Alternate page with proper canonical tag</b> means the page points to a canonical version that is indexed. Google says there is nothing to do.</li>
<li><b>Discovered – currently not indexed</b> means Google found the URL but hasn’t crawled it yet.</li>
<li><b>Crawled – currently not indexed</b> is, in Google’s words, a common message that doesn’t necessarily need attention. For pages that matter, inspect them with the URL Inspection tool.</li>
<li><b>Real errors</b> to fix: important pages blocked by robots.txt, carrying a stray <code>noindex</code>, canonicalised to the wrong URL, returning 404 or redirecting in chains, or missing from the XML sitemap.</li>
</ul>
<p>A real example: when this site relaunched in December 2026 with about 50 URLs, Search Console listed 19 of them as “Discovered – currently not indexed” two weeks later. Nothing was broken; new sites with few links get crawled gradually. The useful response was to keep the sitemap clean, link new pages from older indexed ones and request indexing for the most important URLs, not to rewrite pages that Google had never read.</p>
<h2>2. Technical health</h2>
<ul>
<li>One version of the site: HTTPS only, and either www or non-www, with the other redirecting in a single 301.</li>
<li>No internal links to 404 pages or redirects. Crawl the site and fix links at the source.</li>
<li>Mobile layout that works without zooming or sideways scrolling.</li>
<li>Duplicate pages consolidated (same content on several URLs, printer versions, tracking parameters).</li>
</ul>
<h2>3. Core Web Vitals</h2>
<p>Google’s <a href="{CWV}" rel="noopener">Core Web Vitals page</a> gives the targets: Largest Contentful Paint within <b>2.5 seconds</b>, Interaction to Next Paint under <b>200 milliseconds</b> and Cumulative Layout Shift under <b>0.1</b>. Google highly recommends good Core Web Vitals and says they align with what its core ranking systems reward, but they are one part of page experience, not a switch that decides rankings. Check field data in Search Console first; lab tests in PageSpeed Insights help find the cause.</p>
<h2>4. Titles, descriptions and headings</h2>
<ul>
<li>Each important page targets one search intent and has a unique title that starts with the words people actually search. Search Console’s Performance report shows those words.</li>
<li>Pages with many impressions and few clicks are the quickest wins: the page is being shown, but the title or snippet isn’t earning the click.</li>
<li>Meta descriptions summarise the page. Google’s <a href="{SNIPPET}" rel="noopener">snippet guidelines</a> say it builds snippets mainly from the page content and uses the meta description when it describes the page better, and warns against long strings of keywords.</li>
<li>One H1, then headings that follow the structure of the page.</li>
</ul>
<h2>5. Internal links</h2>
<p>Important pages should be reachable in a few clicks from the home page and linked from related pages with descriptive anchor text. Look for orphan pages (no internal links), money pages buried deep in the site and “related posts” blocks that link to everything instead of what is genuinely related.</p>
<h2>6. Structured data</h2>
<p>Check that schema is valid and, just as important, matches what is visible on the page: Article with author and dates for guides, BreadcrumbList for navigation, Organization or Person for who runs the site, Product or Service where relevant. Structured data helps eligibility for rich results; it doesn’t make thin content rank.</p>
<h2>7. Content quality and trust</h2>
<p>Google’s guidance on <a href="{HELPFUL}" rel="noopener">helpful, reliable, people-first content</a> is the best audit rubric here. It asks whether content shows first-hand expertise, whether pages carry a byline where readers would expect one, and whether bylines lead to more information about the author. It calls trust the most important part of E-E-A-T. In an audit, flag:</p>
<ul>
<li>Pages that only restate what other sites say, with no original experience, data or examples.</li>
<li>Missing or vague authorship, and an About page that doesn’t say who is behind the site.</li>
<li>Outdated facts, prices or screenshots.</li>
<li>Several near-identical pages competing for the same search.</li>
</ul>
<h2>8. Links and mentions</h2>
<p>Review who links to the site and whether any links look bought or spammy. For a small business, the realistic wins are genuine profiles (business listings, professional profiles, the platforms where you actually sell), partners and clients who can mention you, and content good enough that people cite it. Avoid link schemes; they are a risk, not a shortcut.</p>
<h2>9. AI search readiness</h2>
<p>Google’s guide to <a href="{AIOPT}" rel="noopener">optimising for generative AI features</a> says that optimising for AI search is still SEO. For a page to be shown as a supporting link in AI Overviews or AI Mode it must be indexed and eligible to appear with a snippet, and Google says you don’t need special AI text files, markup or Markdown for Google Search. What it does recommend: a unique point of view, non-commodity content, accurate and up-to-date information and a clear structure.</p>
<ul>
<li><b>Google:</b> check that important pages aren’t using <code>nosnippet</code> or a very small <code>max-snippet</code> by accident; Google’s <a href="{GENCTRL}" rel="noopener">generative AI controls</a> page explains that these also limit use in AI Overviews and AI Mode. Blocking <code>Google-Extended</code> doesn’t affect inclusion or ranking in Search.</li>
<li><b>ChatGPT search:</b> OpenAI’s <a href="{OAIBOTS}" rel="noopener">crawler documentation</a> says sites that opt out of <code>OAI-SearchBot</code> won’t be shown in ChatGPT search answers, and that <code>GPTBot</code> is the separate crawler for model training. Check robots.txt, and any firewall or hosting “bot protection”, isn’t blocking the search crawler you want.</li>
<li><b>Bing:</b> verify the site in Bing Webmaster Tools and submit the sitemap, since other search and AI products draw on Bing’s index too.</li>
<li><b>Clear facts:</b> who you are, what you offer, where and at what price, stated plainly and consistently on your site and your public profiles. Direct answers near the top of a page are easy for people and AI systems to quote.</li>
</ul>
<h2>10. The prioritised plan</h2>
<p>Finish with a short list, not a 200-row export: what to fix first (usually indexing and errors on important pages), what to improve next (titles on high-impression pages, thin or duplicate content) and what to build over time (original content and genuine mentions). Re-check Search Console a few weeks after each batch of fixes.</p>
<h2>Want it done for you?</h2>
<p>My <a href="/services/seo-audit.html">SEO and AI search visibility audit</a> covers all ten areas above, with Search Console analysis if you give access, and ends with a prioritised action plan. It is analysis and recommendations; implementation is separate.</p>''',
   faq=[("What is the most important part of a website audit in 2026?", "Indexing. If Google hasn't indexed a page, nothing else on it matters for search. Start with the Page indexing report in Search Console, then move to speed, titles and content."),
        ("Do I need llms.txt or special markup to appear in AI Overviews?", "Not for Google. Google's guide to generative AI features says you don't need new machine-readable files, AI text files or special markup to appear in Google Search; pages need to be indexed and eligible for a snippet."),
        ("How often should I audit my website?", "A full audit once or twice a year, plus quick checks after big changes such as a redesign, a move to a new domain or a large batch of new pages."),
        ("Does an audit include fixing the issues?", "Usually not. An audit diagnoses and prioritises; implementation is a separate job.")],
   cta=("Get a full audit with a clear plan", "SEO, technical, content, backlink and AI search audit with a prioritised action plan, $295.", "audit-your-website-for-seo-ai-search-visibility-and-growth-gaps", "See the SEO audit on Fiverr")),

]

GUIDES.append(dict(path="/blog/how-to-choose-youtube-promotion-service.html", short="Choosing a YouTube promotion service", gig="youtube-ads",
  title="Best YouTube Promotion Services: How to Choose (2026)",
  h1="Best YouTube promotion services: how to choose a legit one",
  desc="How to choose a legit YouTube promotion service: the 5 types compared, 7 questions to ask, warning signs of fake views and how to test one for a few dollars.",
  answer="<b>Short answer:</b> the best YouTube promotion service is one that names its method (Google Ads or YouTube Promote), tells you who will see the video, shares the real ad numbers and never promises a fixed count of views or subscribers. If you have time, start with YouTube’s own Promote tool. If you don’t, hire a specialist for one small test before you spend more.",
  published="2026-12-30", modified="2026-12-30", date_label="30 Dec 2026",
  body=f'''<p>Search for the best YouTube promotion services and you mostly get ranked lists, and some of the sites on them sell views, likes or subscribers by the thousand. This guide takes a different route: it shows you how to judge any provider yourself. To be open about it, I sell YouTube promotion too, so use the same checks on me.</p>
<h2>The 5 types of YouTube promotion service</h2>
<table><thead><tr><th>Type</th><th>How it works</th><th>Good for</th><th>Watch out for</th></tr></thead><tbody>
<tr><td><b>YouTube Promote</b></td><td>You turn a video into an ad inside YouTube Studio</td><td>Testing one video yourself</td><td>Broad targeting</td></tr>
<tr><td><b>Google Ads freelancer</b></td><td>A specialist builds and runs a video campaign for you</td><td>Creators and artists who want better targeting without learning ads</td><td>Anyone who won’t name the method</td></tr>
<tr><td><b>Marketing agency</b></td><td>A team plans content and ads, often for a monthly fee</td><td>Brands with a steady budget</td><td>Fees that aren’t separated from ad spend</td></tr>
<tr><td><b>Organic placement</b></td><td>Playlists, communities, blogs and social posts</td><td>Slow, steady discovery</td><td>“Organic” used as a cover name for bots</td></tr>
<tr><td><b>View and subscriber sellers</b></td><td>You buy a fixed number</td><td>Nobody</td><td>It breaks YouTube’s rules</td></tr>
</tbody></table>
<p>The last type is the one to avoid. YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a> bans anything that artificially increases views, likes or other metrics. It also warns that if you hire someone to promote your channel, a method that breaks the rules can get your content removed or your channel taken down, even though you didn’t do it yourself.</p>
<h2>7 questions to ask before you pay</h2>
<ol>
<li><b>“What exactly will you use to promote my video?”</b> You want to hear Google Ads, YouTube Promote or named placements. “Our private network” is not an answer.</li>
<li><b>“Who will see it?”</b> A real campaign has settings: countries, languages, interests, topics or similar channels.</li>
<li><b>“Is the ad budget included?”</b> Some services include it in the price and others charge a fee on top. Neither is wrong, but you should know which one you are buying.</li>
<li><b>“What numbers will you share at the end?”</b> When a third party runs Google ads for you, Google’s <a href="https://support.google.com/adspolicy/answer/9457109" rel="noopener">guide for advertisers</a> says you have the right to know at least the clicks, the impressions and the total cost.</li>
<li><b>“Do you charge a management fee?”</b> Google’s <a href="https://support.google.com/adspolicy/answer/16489093" rel="noopener">transparency rules</a> say third parties must tell customers about a management fee in writing before the first purchase.</li>
<li><b>“What do you need from me?”</b> A video link is enough for a promotion. Never give anyone your Google password. If someone needs access, add them as a user with limited permissions instead.</li>
<li><b>“Can you guarantee 1,000 subscribers?”</b> This one is a test. An honest provider says no, because viewers decide that themselves.</li>
</ol>
<h2>Warning signs of a fake service</h2>
<ul>
<li>A fixed number of views, likes, watch hours or subscribers for a set price.</li>
<li>Delivery measured in hours, whatever the video is about. Real ads have to pass Google’s ad review first.</li>
<li>No questions about your video, your audience or your country.</li>
<li>The same shop sells followers for every social network.</li>
<li>Reviews that only talk about speed and never about targeting, communication or results.</li>
</ul>
<p>For what happens to channels that use these services, read <a href="/blog/is-youtube-promotion-safe.html">is YouTube promotion safe?</a></p>
<h2>How to test a service for a small budget</h2>
<ol>
<li><b>Choose one good video.</b> Take one that already holds viewers well, with a clear title and thumbnail. Ads can’t rescue a video people click away from; <a href="/blog/youtube-thumbnail-and-hook-before-ads.html">fix the thumbnail and hook first</a>.</li>
<li><b>Write down today’s numbers:</b> views, average view duration and subscribers.</li>
<li><b>Order the smallest package</b>, and change nothing else on the video while it runs.</li>
<li><b>Open Traffic sources in YouTube Analytics.</b> Views from real ads are listed under YouTube advertising. A jump from unknown external sites with almost no watch time is a bad sign. Here is <a href="/blog/youtube-ad-views-in-analytics.html">how ad views show in Analytics</a>.</li>
<li><b>Work out what you got.</b> Divide the price by the views, then by the new subscribers. Compare that with a small YouTube Promote test on the same video.</li>
</ol>
<h2>Do it yourself or hire someone?</h2>
<p>Use <a href="{PROMOTE}" rel="noopener">YouTube Promote</a> yourself if you have one video, a small budget and broad targeting is fine. Hire a specialist if you need viewers in one country, fans of a certain genre or several videos promoted at once, or if you simply don’t want to learn ads. The full comparison is in <a href="/blog/youtube-promote-vs-google-ads.html">YouTube Promote vs Google Ads</a>, and typical prices are in <a href="/blog/youtube-promotion-cost.html">how much YouTube promotion costs</a>.</p>
<h2>How my service answers the same questions</h2>
<p>I use Google Ads video campaigns. The audience is built around your niche, or US viewers only with the <a href="/services/usa-youtube-promotion.html">USA package</a>. The ad budget is included, you only send a link, and you get a summary at the end. I don’t guarantee views or subscribers. You order through Fiverr, so your payment is held until delivery. See <a href="/services/youtube-video-promotion.html">YouTube promotion services</a> for the packages, from $10.</p>''',
  faq=[("What is the best YouTube promotion service?", "There isn’t one best service for everyone. YouTube’s own Promote tool is the simplest if you want to do it yourself. A Google Ads specialist is better if you need a certain country, genre or audience. Avoid any service that sells a fixed number of views or subscribers."),
       ("Are YouTube promotion services legit?", "Services that run real ads through Google Ads or YouTube Promote are legitimate, because YouTube allows creators to advertise their videos. Services that deliver a set number of views or subscribers are usually selling artificial engagement, which YouTube’s policy bans."),
       ("Can a promotion service get my channel removed?", "Yes, if it uses methods that break YouTube’s rules. YouTube says the actions of someone you hire to promote your channel can lead to content removal or a channel takedown."),
       ("How much should I spend on a first test?", "Start with the smallest package or budget offered. A small test on one good video tells you the cost per view and per subscriber before you decide to spend more.")],
  cta=("Try one video first", "Real Google Ads to viewers in your niche, ad budget included, from $10. No bots and no guaranteed numbers.", "do-top-youtube-channel-promotion", "See packages on Fiverr")))

# --- New guides 2027-01-01 (inserted at the top so they show in related-guide lists) ---
from content import RELATED, REACH, LINKYT, YTENGAGE, ENDSCREEN, TITLETIPS, DESCTIPS
LAYOUT = "https://support.google.com/youtube/answer/3219384"
CUSTOMIZE = "https://support.google.com/youtube/answer/3027950"
SECTIONS = "https://support.google.com/youtube/answer/3027787"
POSTS = "https://support.google.com/youtube/answer/9409631"
COLLAB = "https://support.google.com/youtube/answer/16554898"
PROMOTE_MANAGE = "https://support.google.com/youtube/answer/16869935"

GUIDES.insert(0, dict(path="/blog/promote-youtube-channel-free.html", short="Promote your YouTube channel for free", gig="organic",
  title="How to Promote Your YouTube Channel for Free (2026)",
  h1="How to promote your YouTube channel for free: 9 channel-level steps",
  desc="Free ways to promote a YouTube channel, not just one video: channel trailer, Home tab sections, playlists, Shorts, posts, the collaboration feature and where to share. Based on YouTube Help.",
  answer="<b>Short answer:</b> make the channel page itself do the selling (a clear description, a channel trailer for new visitors, a featured video for subscribers and playlists on the Home tab), then bring people to it with Shorts that link to your long videos, posts in the Subscriptions feed, collaborations with creators in your niche and sharing where your audience already spends time. None of this costs money; it costs consistency.",
  published="2027-01-01", modified="2027-01-01", date_label="1 Jan 2027",
  body=f'''<p>Most advice on free YouTube promotion is about one video: a better title, a better thumbnail, a share in the right group. That matters, and it’s covered in <a href="/blog/how-to-promote-youtube-video.html">how to promote a YouTube video</a>. But a channel grows when someone who liked one video finds a reason to watch the next one and subscribe. This guide is about that step: promoting the <b>channel</b>, for free, with the tools YouTube already gives you.</p>
<h2>1. Make the channel page explain itself in five seconds</h2>
<p>When a viewer taps your name, they land on your channel page and decide quickly whether it’s for them. YouTube’s help page on <a href="{CUSTOMIZE}" rel="noopener">channel customization</a> splits the settings into two tabs in YouTube Studio under <b>Customization</b>: the <b>Home tab</b> (channel trailer, featured video and sections) and the <b>Profile tab</b> (profile picture, banner, video watermark, name, handle, description and links).</p>
<ul>
<li><b>Description:</b> say who the channel is for and what they’ll get, in plain words, in the first sentence. Use the words people would search for your topic, once, naturally.</li>
<li><b>Banner:</b> your topic and, if you have one, your upload schedule.</li>
<li><b>Links:</b> your website, music links or newsletter, so fans can follow you off YouTube too.</li>
</ul>
<h2>2. Add a channel trailer for people who haven’t subscribed</h2>
<p>YouTube lets you show a different video to new visitors and to returning subscribers. According to YouTube Help on <a href="{LAYOUT}" rel="noopener">customizing your channel layout</a>, you add a <b>Channel trailer</b> for non-subscribers and a <b>Spotlight</b> (featured) video for returning subscribers from <b>Customization &gt; Home tab &gt; Layout &gt; Add section</b>. The same page notes that ads don’t show on the channel trailer by default (unless the video has third-party claimed content).</p>
<p>A good trailer is short and answers one question: why subscribe? Show the best 20 to 40 seconds of what you make and say what comes next. For subscribers, spotlight your newest upload or your best video that leads into a series.</p>
<h2>3. Organise the Home tab into sections and playlists</h2>
<p>The Home tab can hold up to 12 custom sections, per the same <a href="{LAYOUT}" rel="noopener">layout help page</a>; by default it shows Shorts, uploads, created playlists and public subscriptions. Replace the defaults with sections that guide a new viewer: “Start here”, your most popular videos, then one playlist per series or topic (YouTube Help on <a href="{SECTIONS}" rel="noopener">channel sections</a> explains the options). Playlists matter because they play one video after another, so a visitor who starts one often watches several, which is exactly what turns a viewer into a subscriber.</p>
<h2>4. Use Shorts as trailers for your long videos</h2>
<p>Shorts reach people who don’t follow you yet, through their own feed. The free trick is to connect them to your channel’s long videos: cut the strongest 20 to 40 seconds of a video into a Short and add the full video as its <a href="{RELATED}" rel="noopener">related video</a>, which shows as a tappable link. If your Shorts get views but few subscribers, read <a href="/blog/shorts-views-but-no-subscribers.html">Shorts views but no subscribers</a>.</p>
<h2>5. Post to the Subscriptions feed between uploads</h2>
<p>YouTube <a href="{POSTS}" rel="noopener">posts</a> let you share text, images, polls, quizzes, GIFs, music and videos with your audience. YouTube says posts appear on your channel’s Posts tab or Home tab shelf and may also show on viewers’ home page and Subscriptions feed; image posts can also appear in the Shorts feed. Posts aren’t available if the channel is set as made for kids or on a supervised account. Use them to ask what people want next, share a behind-the-scenes photo or point to an older video that fits a current trend. Each one reminds subscribers you exist, for free.</p>
<h2>6. Collaborate with the built-in collaboration feature</h2>
<p>Collaborating used to mean a shout-out and hoping viewers followed the link. YouTube now has a feature for it: per YouTube Help on <a href="{COLLAB}" rel="noopener">inviting collaborators</a>, you can add up to 10 creators as collaborators on a video or Short. Once they accept, each collaborator’s name and a subscribe button appear on the video, it shows on their channel page, and YouTube aims to recommend it to the audiences of all the channels involved. You add collaborators in the upload flow under <b>Details &gt; Show more &gt; Collaboration</b>. Revenue and public views stay with the channel that uploaded it.</p>
<p>The easiest partners are channels your viewers already watch: the Audience tab in YouTube Analytics lists them. Offer something useful to their audience, not just a swap.</p>
<h2>7. Share where your audience already is</h2>
<p>Put your channel link in your email signature, website, newsletter, Discord and other social profiles, and share new videos in communities where your topic is welcome. Add something useful to each post instead of a bare link, follow each community’s rules and never paste links into other creators’ comments, which YouTube treats as spam. Views from these places show as External in your traffic sources, so you can see which ones work.</p>
<h2>8. Be findable in search</h2>
<p>Search keeps sending viewers to a channel long after an upload. YouTube’s <a href="{TITLETIPS}" rel="noopener">title and thumbnail tips</a> and <a href="{DESCTIPS}" rel="noopener">description tips</a> recommend accurate titles with the important words first, and describing the video in the first lines of the description. For a step-by-step method, see <a href="/blog/youtube-video-title-for-search.html">how to write a YouTube title for search</a>.</p>
<h2>9. Keep a schedule you can actually keep</h2>
<p>Promotion works best when there is something new to find. Pick a pace you can sustain, whether that’s weekly or twice a month, say it on your banner and keep it. Reply to early comments on each upload: it turns one-off viewers into a community that comes back.</p>
<h2>What not to do</h2>
<p>Skip sub-for-sub groups, view exchanges and anyone selling a fixed number of subscribers. YouTube’s <a href="{FAKE}" rel="noopener">fake engagement policy</a> names sub-for-sub offers as not allowed, and warns that methods used by someone you hire can lead to content removal. More in <a href="/blog/is-youtube-promotion-safe.html">is YouTube promotion safe?</a></p>
<h2>How to tell what’s working</h2>
<p>Once a month, open YouTube Analytics and check <a href="{REACH}" rel="noopener">traffic sources</a> (which routes bring viewers), subscribers gained by video, and returning versus new viewers. Do more of what brings subscribers, less of what only brings views. When you want to reach people beyond what free methods can, add a small ad: see <a href="/blog/advertise-youtube-channel.html">how to advertise a YouTube channel</a>, or let someone handle discovery through <a href="/services/organic-youtube-promotion.html">organic YouTube promotion</a>. For the wider picture, read <a href="/blog/organic-youtube-promotion-what-works.html">what really works in organic YouTube promotion</a> and <a href="/blog/first-1000-youtube-subscribers.html">how to get your first 1,000 subscribers</a>.</p>''',
  faq=[("How can I promote my YouTube channel for free?", "Set up the channel page (description, channel trailer, featured video, playlists on the Home tab), cut Shorts that link to your long videos, use posts between uploads, collaborate with creators through YouTube’s collaboration feature, share in communities where your topic is welcome and keep a steady upload schedule."),
       ("What is the difference between promoting a video and promoting a channel?", "Promoting a video gets one upload seen. Promoting a channel gives people who liked that video a reason to watch the next one and subscribe: a clear channel page, playlists, a trailer for new visitors and regular uploads."),
       ("Do YouTube collaborations help a small channel grow?", "They can. With YouTube’s collaboration feature, up to 10 creators can be added to one video, each gets a subscribe button on it, and YouTube aims to recommend the video to all of their audiences."),
       ("Is sub-for-sub a good way to promote a channel?", "No. YouTube’s fake engagement policy names sub-for-sub offers as not allowed, and subscribers gained that way rarely watch your videos.")],
  cta=("Want help with discovery?", "Organic YouTube promotion through niche playlists, suggested videos and web placements, from $20. No bots and no guaranteed numbers.", "promote-your-youtube-video-in-usa-and-canada", "See organic promotion on Fiverr")))

GUIDES.insert(1, dict(path="/blog/advertise-youtube-channel.html", short="Advertise your YouTube channel", gig="youtube-ads",
  title="How to Advertise Your YouTube Channel (2026 Guide)",
  h1="How to advertise your YouTube channel: Promote, Google Ads or hiring help",
  desc="How to advertise a YouTube channel to get subscribers, not just views: which video to run as the ad, YouTube Promote steps and goals, when to use Google Ads, budgets and how to read results.",
  answer="<b>Short answer:</b> pick one video that already holds viewers and leads into more of your videos, then run it as an ad with YouTube Promote (in YouTube Studio under Content &gt; Promotions) or a Google Ads video campaign, with the goal set to subscribers or views. Set a small budget and end date, send paid viewers to a playlist or series, and judge the ad by subscribers and returning viewers, not by views alone.",
  published="2027-01-01", modified="2027-01-01", date_label="1 Jan 2027",
  body=f'''<p>You can’t advertise a channel as such: YouTube ads are always a video. So advertising a channel means choosing the right video to run as the ad, the right goal and the right place to send people afterwards. Done well, the ad brings viewers who stay for a second and third video and subscribe. This guide covers how to do that with YouTube’s own tool, with Google Ads, or by hiring help. If you’d rather start free, read <a href="/blog/promote-youtube-channel-free.html">how to promote your YouTube channel for free</a> first.</p>
<h2>Step 1: choose the video that sells the channel</h2>
<p>The best ad for a channel is rarely the channel trailer or your newest upload. It is the video that already does the job organically:</p>
<ul>
<li><b>It holds viewers.</b> Check average view duration in YouTube Analytics; ads amplify what a video already does.</li>
<li><b>It represents the channel.</b> A viewer who likes it should like your other videos too.</li>
<li><b>It leads somewhere.</b> It’s part of a series or playlist, and its end screen points to the next video.</li>
</ul>
<p>If the title, thumbnail or first seconds are weak, fix them before paying: see <a href="/blog/youtube-thumbnail-and-hook-before-ads.html">fix your thumbnail and hook before ads</a>.</p>
<h2>Step 2: the simplest way, YouTube Promote</h2>
<p>YouTube’s help page on <a href="{PROMOTE_MANAGE}" rel="noopener">creating and managing promotions</a> says Promote helps bring new subscribers to your channel, increase views and engagement, and get more clicks to your website. To start one:</p>
<ol>
<li>In YouTube Studio, select <b>Content</b>, then the <b>Promotions</b> tab, then <b>New Promotion</b>.</li>
<li>The first time, link an existing Google Ads account or create one (billing must be set up). Only one Google Ads account can be linked to Promotions at a time.</li>
<li>Choose a <b>goal</b>. For channel growth, pick the subscriber goal if it’s offered for your video.</li>
<li>Choose the <b>video</b> and check the auto-filled headline and description.</li>
<li>Set <b>targeting</b>: language, country, age, gender or interests. YouTube says the promotion is shown to people most likely to engage with your channel.</li>
<li>Set a <b>budget and end date</b>, then select Promote.</li>
</ol>
<p>The video must be public or unlisted, at least 10 seconds long and meet Google’s ad policies. To show it only in certain countries, see <a href="/blog/youtube-ads-location-targeting-us-uk-canada.html">how to show YouTube ads only in the US, UK or Canada</a>.</p>
<h2>Step 3: when to use Google Ads instead</h2>
<p>Promote is built for speed. A Google Ads video campaign gives more control: several audiences and videos in one campaign, placements, detailed reports and conversion goals. After you <a href="{LINKYT}" rel="noopener">link your YouTube channel to Google Ads</a>, Google Ads can also <a href="{YTENGAGE}" rel="noopener">count channel subscriptions as conversions</a> and optimise a Demand Gen campaign for them; here is <a href="/blog/youtube-subscribers-as-google-ads-conversions.html">how that setup works</a>. For a side-by-side comparison, read <a href="/blog/youtube-promote-vs-google-ads.html">YouTube Promote vs Google Ads</a>.</p>
<h2>How much to spend</h2>
<p>There is no fixed price: you set the budget. Start with a small test on one video, run it for about a week and change nothing else on the video meanwhile, so you can see what the ad did. Then keep, adjust or stop it. What promotion costs in practice, including done-for-you packages, is in <a href="/blog/youtube-promotion-cost.html">how much it costs to promote a YouTube video</a>.</p>
<h2>Send paid viewers somewhere</h2>
<p>An ad view is only the start. Make sure the promoted video’s <a href="{ENDSCREEN}" rel="noopener">end screen</a> shows a subscribe element and the next video or playlist, pin a comment pointing to the series, and keep the Home tab tidy, with a trailer for new visitors, because some viewers tap your name before they subscribe.</p>
<h2>How to read the results</h2>
<p>Promote reports cost, impressions, views, engagement, website visits and subscribers. YouTube defines subscribers here as people who subscribed after watching at least 10 seconds of the video or clicking the promotion within the past 3 days. Three points from the same help page are worth knowing before you judge:</p>
<ul>
<li>Subscribers and watch time earned through Promote <b>don’t count toward YouTube Partner Program eligibility</b>.</li>
<li>Promotion performance <b>does not affect organic recommendations</b>, either up or down.</li>
<li>Paid viewers are new to you, so their retention and click-through rate can differ from your regular audience’s.</li>
</ul>
<p>So judge the ad by what it’s for: new subscribers at a cost you’re happy with, and whether those people come back for your next upload. In Analytics, paid views appear under YouTube advertising; see <a href="/blog/youtube-ad-views-in-analytics.html">what YouTube advertising views mean</a>.</p>
<h2>Or hire someone to run it</h2>
<p>If you don’t want to learn ad settings, a specialist can run the campaign. The rule is the same as for any promotion: real ads with a Sponsored label, no fixed numbers of views or subscribers. My <a href="/services/youtube-video-promotion.html">YouTube video promotion</a> runs Google Ads to viewers in your niche with the ad spend included (from $10 for Basic, $30 Standard, $90 Premium at the current year-end offer prices). If you want campaigns built in your own Google Ads account, see <a href="/services/google-ads-for-youtube.html">Google Ads setup for YouTube videos</a> (from $155, ad spend paid by you). Before you hire anyone, read <a href="/blog/how-to-choose-youtube-promotion-service.html">how to choose a YouTube promotion service</a>.</p>''',
  faq=[("Can you advertise a whole YouTube channel?", "Not directly: YouTube ads always run a video. To advertise a channel, run the video that best represents it, choose a subscriber or views goal, and point its end screen to a playlist or the next video."),
       ("How do I advertise my YouTube channel?", "Use YouTube Promote in YouTube Studio (Content, Promotions, New Promotion) or a Google Ads video campaign. Choose a goal, a video, targeting, a budget and an end date. Google Ads gives more control; Promote is quicker."),
       ("Do subscribers from ads count for monetization?", "No. YouTube says subscribers and watch time earned through Promote don’t count toward YouTube Partner Program eligibility."),
       ("Will advertising hurt my channel’s organic reach?", "YouTube’s help page says the performance of your promotions does not affect organic recommendations.")],
  cta=("Want the ads run for you?", "Google Ads to viewers in your niche, ad spend included, from $10. No bots and no guaranteed numbers.", "do-top-youtube-channel-promotion", "See video promotion on Fiverr")))

# Apply expanded versions (deeper guides), keeping published date and updating modified date
from expand1 import EXPANDED as _EX1
for _g in GUIDES:
    if _g["path"] in _EX1:
        _g.update(_EX1[_g["path"]])
        _g["modified"] = _EX1[_g["path"]].get("modified", "2026-12-03")
        _g["date_label"] = _EX1[_g["path"]].get("date_label", "3 Dec 2026")

# Pages updated directly in this file (not via expand1): set their modified date here
_MOD = {"/blog/facebook-instagram-ads-not-converting.html": ("2026-12-31", "31 Dec 2026"),
        "/blog/google-search-ads-small-business-checklist.html": ("2026-12-30", "30 Dec 2026"),
        "/blog/facebook-business-page-checklist.html": ("2026-12-29", "29 Dec 2026"),
        "/blog/organic-youtube-promotion-what-works.html": ("2027-01-02", "2 Jan 2027"),
        "/blog/grow-video-podcast-on-youtube.html": ("2026-12-28", "28 Dec 2026"),
        "/blog/promote-album-or-video-series-youtube.html": ("2026-12-28", "28 Dec 2026")}
for _g in GUIDES:
    if _g["path"] in _MOD:
        _g["modified"], _g["date_label"] = _MOD[_g["path"]]
