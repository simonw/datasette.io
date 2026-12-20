---
title: 'How datasette.io (and the Datasette advent calendar) are built on top of Datasette'
video_id: g3VUzwIihqU
duration: "7:56"
---

Let's talk about how the Datasette website works. This is [datasette.io](https://datasette.io/), and it's a website powered, unsurprisingly, by Datasette itself.

![The datasette.io homepage. Navigation links for Uses, Documentation, Tutorials, Examples, Plugins, Tools and News sit above the Datasette logo, the tagline "Find stories in data" and a search box. Below is a purple Datasette Advent panel showing the day 18 video, Search open data portals and import data into Datasette.](/static/videos/day-19-how-datasette-io-works/frame-005.jpg)
*[0:05](https://www.youtube.com/watch?v=g3VUzwIihqU&t=5s) The datasette.io homepage*

It may not look like Datasette. The homepage is a homepage for a website. You can navigate through to different pages on that site.

But if you go to [datasette.io/content](https://datasette.io/content), you can see this is just Datasette. It's a big database called `content` with a whole bunch of tables in.

![The standard Datasette database page for content: 19 tables, 3 views, 1 query, 27.0 MB. A custom SQL query box contains "select \* from advent". The tables listed start with advent, 18 rows, with columns year, day, title, video\_id, link and notes, then assets with 1,662 rows.](/static/videos/day-19-how-datasette-io-works/frame-020.jpg)
*[0:20](https://www.youtube.com/watch?v=g3VUzwIihqU&t=20s) datasette.io/content*

And in fact, if you go to [datasette.io/-/](https://datasette.io/-/), you can see the regular Datasette interface. You can see all of those databases. There's content, there's a Dogsheep, simon-blog, global-power-plants, a bunch of example databases as well.

![The Datasette index page: 7 databases, 31 tables, 3 views, 1 query. A search box sits above recently visited tables and a row of database filters: content, docs-index, dogsheep-index, simon-blog, tils, global-power-plants and legislators.](/static/videos/day-19-how-datasette-io-works/frame-035.jpg)
*[0:35](https://www.youtube.com/watch?v=g3VUzwIihqU&t=35s) The regular Datasette interface at datasette.io/-/*

And this content database is the one that does most of the work. It has things like a table with news that's published on the site's homepage. There's Python packages and plugins.

And then my favourite table is a brand new one I created just a few weeks ago. And that's this [advent table](https://datasette.io/content/advent). This is the table that powers our Advent calendar.

![The advent table in the content database, 18 rows. A suggested chart shows the distribution of day. The rows have year, day, title, video\_id, link and notes columns, starting with 2026, day 1, Large CSV imports in Datasette.](/static/videos/day-19-how-datasette-io-works/frame-055.jpg)
*[0:55](https://www.youtube.com/watch?v=g3VUzwIihqU&t=55s) The advent table*

If we go back to the homepage, the Advent calendar is displayed as this grid here.

![The Advent calendar on the homepage, a purple grid of 25 numbered doors, five per row. The first four are open and show video thumbnails, and door 18 is highlighted.](/static/videos/day-19-how-datasette-io-works/frame-060.jpg)
*[1:00](https://www.youtube.com/watch?v=g3VUzwIihqU&t=60s) The calendar grid on the homepage*

But you can also click through to the individual videos within the calendar. Those are on video pages. And you can also see [a list of every video](https://datasette.io/videos) on the site. All video transcripts. That's all of these, currently just for the Advent calendar, but I plan to use this for more video content in the future.

![The Datasette videos page, a list of videos each with a thumbnail, its day and duration: Large CSV imports in Datasette, Datasette Charts, Creating tables and data entry in Datasette, Datasette in WebAssembly using Datasette Lite, Datasette Agent and Datasette Apps.](/static/videos/day-19-how-datasette-io-works/frame-075.jpg)
*[1:15](https://www.youtube.com/watch?v=g3VUzwIihqU&t=75s) Every video on the site*

The Datasette website is built on something I call the [Baked Data architectural pattern](https://simonwillison.net/2021/Jul/28/baked-data/). The key idea is that the data behind the site, in our case that's SQLite databases, is deployed alongside the application code itself. They are one and the same thing. Bake that data into the deployment asset for the site.

![A post on Simon Willison's Weblog from 28th July 2021, The Baked Data architectural pattern. It defines Baked Data as "bundling a read-only copy of your data alongside the code for your application, as part of the same deployment".](/static/videos/day-19-how-datasette-io-works/frame-085.jpg)
*[1:25](https://www.youtube.com/watch?v=g3VUzwIihqU&t=85s) The Baked Data architectural pattern*

And all of this is open source on GitHub. If you go to the [datasette.io repository](https://github.com/simonw/datasette.io), you can see everything that constructs that website.

![The simonw/datasette.io repository on GitHub, described as the official project website for Datasette. It has 593 commits and folders including .github/workflows, blog-content, for, plugins, scripts, static and templates. The latest commit is "Day 18 video transcript: Search open data portals".](/static/videos/day-19-how-datasette-io-works/frame-100.jpg)
*[1:40](https://www.youtube.com/watch?v=g3VUzwIihqU&t=100s) The datasette.io repository on GitHub*

It's all managed through GitHub Actions. So there's [a deploy script](https://github.com/simonw/datasette.io/blob/main/.github/workflows/deploy.yml) here which checks out all of the code, fetches some additional database files, runs a soundness check to make sure that everything is still working correctly, and then deploys the site to [Fly.io](https://fly.io/), the hosting provider.

![The end of .github/workflows/deploy.yml. The steps are Build databases, which runs scripts/build.sh, Soundness check, which runs scripts/test.sh, Upload content.db to S3, Upload simon-blog.db to S3, Install Fly, and Deploy to Fly, which runs scripts/deploy.sh.](/static/videos/day-19-how-datasette-io-works/frame-115.jpg)
*[1:55](https://www.youtube.com/watch?v=g3VUzwIihqU&t=115s) The GitHub Actions deploy workflow*

Most of the work is in these three scripts. The [build script](https://github.com/simonw/datasette.io/blob/main/scripts/build.sh) builds those databases, mostly using tools like [sqlite-utils](https://sqlite-utils.datasette.io/) and [yaml-to-sqlite](https://github.com/simonw/yaml-to-sqlite) to load things into that `content.db` database.

![scripts/build.sh on GitHub. Under the comment "Populate advent table for the homepage advent calendar" it runs sqlite-utils content.db 'drop table if exists advent', then yaml-to-sqlite content.db advent advent.yaml, then sqlite-utils transform content.db advent --pk year --pk day. Similar blocks populate the news, example\_csvs and uses tables.](/static/videos/day-19-how-datasette-io-works/frame-125.jpg)
*[2:05](https://www.youtube.com/watch?v=g3VUzwIihqU&t=125s) scripts/build.sh*

The [test script](https://github.com/simonw/datasette.io/blob/main/scripts/test.sh) runs a bunch of tests using the [`datasette --get`](https://docs.datasette.io/en/stable/getting\_started.html\#datasette-get) option. This is an option that lets you run Datasette and say, "Hey, does the homepage contain the text 'Datasette Advent'? Does the videos page contain this thing here?"

![scripts/test.sh on GitHub, a list of checks such as test\_path\_contains "/" "Datasette Advent", test\_path\_contains "/advent" "2026-day-1", test\_path "/plugins", test\_path "/tools/shapefile-to-sqlite", test\_path "/blog/2026/new-blog" and test\_path "/robots.txt".](/static/videos/day-19-how-datasette-io-works/frame-145.jpg)
*[2:25](https://www.youtube.com/watch?v=g3VUzwIihqU&t=145s) scripts/test.sh*

It tests that all of these different pages exist and don't 404. So it's a good way to do a very simple set of automation tests, just to make sure that the site hasn't broken in various ways.

And then the [deploy.sh script](https://github.com/simonw/datasette.io/blob/main/scripts/deploy.sh) uses the `datasette publish fly` command. That's from [a plugin for Datasette](https://datasette.io/plugins/datasette-publish-fly) for publishing databases to Fly, and it sends it all of the different SQLite databases. It gives it additional custom templates, installs various plugins and throws in a few additional options.

![scripts/deploy.sh on GitHub. The datasette publish fly command lists content.db, docs-index.db, dogsheep-index.db, simon-blog.db, tils.db, global-power-plants.db and legislators.db, then --app datasette-io, --template-dir=templates, --metadata=metadata.yml, --plugins-dir=plugins, --static=static:static and a long series of --install options for plugins such as datasette-render-markdown, datasette-template-sql and datasette-charts.](/static/videos/day-19-how-datasette-io-works/frame-165.jpg)
*[2:45](https://www.youtube.com/watch?v=g3VUzwIihqU&t=165s) scripts/deploy.sh*

But this is all stuff which deploys an instance of Datasette that renders that datasette.io website.

I'll show you the [custom templates](https://github.com/simonw/datasette.io/tree/main/templates). This is the `index.html` template. This is the custom homepage that you see when you visit datasette.io. And then most of the other pages live in this folder here.

Datasette has a rule that says that if there's a 404, if it can't find a page, it looks in the [pages folder of the templates directory](https://docs.datasette.io/en/stable/custom\_templates.html\#custom-pages) to see if there's something that matches. So you'll see we've got things like `advent.html`, which is what shows up when you hit datasette.io/advent. And there's `blog.html` and `desktop.html`.

![The templates/pages folder on GitHub. It contains folders named blog/{yyyy}, for, news, plugins, tools, tutorials and videos, followed by files including advent.html, blog.html and desktop.html.](/static/videos/day-19-how-datasette-io-works/frame-195.jpg)
*[3:15](https://www.youtube.com/watch?v=g3VUzwIihqU&t=195s) The templates/pages folder*

And then crucially, you can put replacement variables in the filename. So `blog/{yyyy}/{slug}.html`.

These are the pages that appear when you're navigating to blog entries. If you go to [datasette.io/blog](https://datasette.io/blog), click on one of these, you'll see that the URL here is `/blog/2026/september-security-releases/`

![A blog entry on datasette.io titled Datasette 1.0a39 and 0.65.4 security releases, dated 11th September 2026. The address bar shows https://datasette.io/blog/2026/september-security-releases/](/static/videos/day-19-how-datasette-io-works/frame-230.jpg)
*[3:50](https://www.youtube.com/watch?v=g3VUzwIihqU&t=230s) A blog entry*

And then when you actually look at the templates, that maps to [this template here](https://github.com/simonw/datasette.io/blob/main/templates/pages/blog/%7Byyyy%7D/%7Bslug%7D.html), which starts by running a SQL query, selecting `*` from `blog_posts` where `year = :year and slug = :slug`.

![The {slug}.html template on GitHub. It extends page\_base.html, then sets posts to the result of sql("select \* from blog\_posts where year = :year and slug = :slug") with the yyyy and slug values from the URL, against the content database. The next line is set post = posts\[0\] if posts else raise\_404("Blog post not found"). The rest is HTML for the title, date, author and post body.](/static/videos/day-19-how-datasette-io-works/frame-240.jpg)
*[4:00](https://www.youtube.com/watch?v=g3VUzwIihqU&t=240s) The template for a blog entry*

If that query works, it sets that to a `post` variable. If it doesn't, it raises a 404. And then the rest of this page is a custom template showing how that blog entry should be displayed.

Let's look at how the Advent calendar works. We have a file called [advent.yaml](https://github.com/simonw/datasette.io/blob/main/advent.yaml), and this defines, for the year 2026 and for day one, what's the title? What's the YouTube video ID? What link should it use? And then what notes should be displayed on that Advent calendar entry?

![advent.yaml on GitHub. Each entry has year, day, title, video\_id, link and notes keys. The first is year 2026, day 1, title Large CSV imports in Datasette, with a link to a post on simonwillison.net and Markdown notes. Entries for day 2, Datasette Charts, and day 3, Creating tables and data entry in Datasette, follow.](/static/videos/day-19-how-datasette-io-works/frame-260.jpg)
*[4:20](https://www.youtube.com/watch?v=g3VUzwIihqU&t=260s) advent.yaml*

Then the data from this YAML file is used to populate the advent table. And then the custom template at `templates/pages/advent.html` includes an include `_advent_calendar.html`.

And [that is the template](https://github.com/simonw/datasette.io/blob/main/templates/\_advent\_calendar.html) which runs that SQL query, which pulls in the information for the specified year and renders that as a calendar interface with those little doors.

![The \_advent\_calendar.html template on GitHub. A recursive SQL query generates the days 1 to 25, then left joins them against the advent table for the given year, selecting the day, whether it is open (advent.video\_id is not null), the title, video\_id, notes and the path to a matching transcript in the videos table. Below it is the HTML that loops over the open days and outputs a lite-youtube element for each.](/static/videos/day-19-how-datasette-io-works/frame-285.jpg)
*[4:45](https://www.youtube.com/watch?v=g3VUzwIihqU&t=285s) The SQL query behind the calendar*

This is also where the JavaScript works that does the little sparkling effect when the doors open.

But there's one last aspect of how this works that's worth exploring. Each of our Advent calendar videos gets a page like this. This is a video page with the YouTube embed at the top, and then a mixture of text and still images snapshotted from that video, arranged on the page.

![The page for the first video, Large CSV imports in Datasette. Under the title it says "Transcript of this video (3:42), day 1 of Datasette Advent 2026", then there is an embedded YouTube player, followed by the first paragraphs of the transcript and the top of a frame from the video.](/static/videos/day-19-how-datasette-io-works/frame-305.jpg)
*[5:05](https://www.youtube.com/watch?v=g3VUzwIihqU&t=305s) A video page*

This is so people who don't want to sit through a video can still access that content. Makes the content available to search engines as well.

And the secret behind these is that they are almost entirely built for me by [Claude Code](https://claude.com/product/claude-code), based on the YouTube subtitles, which I've already reviewed, and taking snapshots of that video to help illustrate the transcript.

In the repository, these live in a [videos folder](https://github.com/simonw/datasette.io/tree/main/videos) where each one of them is a Markdown file. Here's yesterday's calendar entry. If we look at the code, it's got a little piece of YAML front matter at the beginning, giving its title, video ID and the duration. And the rest of it is regular Markdown with embedded images. And the preview will even show us what that page is going to look like.

![videos/day-18-search-open-data-portals.md on GitHub in Preview mode. The front matter is shown as a table: title Search open data portals and import data into Datasette, video\_id oFLKMW2BvLA, duration 3:31. Below it is the rendered first paragraph of the transcript and its first image.](/static/videos/day-19-how-datasette-io-works/frame-340.jpg)
*[5:40](https://www.youtube.com/watch?v=g3VUzwIihqU&t=340s) A transcript as a Markdown file*

And those Markdown files are built for me by Claude Code. I've actually got a single long-running thread for that Advent calendar. And because this one thread has built all of these videos, I'm now at a point where I can literally say to it, "New video, check my blog's Atom feed and do your thing."

![A Claude Code session called Homepage advent calendar. Simon's message reads "New video check my blog's atom feed and do your thing". The replies below report that day 18 is "Search open data portals and import data into Datasette", that the published video is the same length as the edited cut, 3:31, that thirteen moments stand out as frames, and that the page is built and the tests pass.](/static/videos/day-19-how-datasette-io-works/frame-375.jpg)
*[6:15](https://www.youtube.com/watch?v=g3VUzwIihqU&t=375s) "New video check my blog's atom feed and do your thing"*

And that's enough for it to kick in, fetch the latest YouTube URL from my blog, download that video, turn that video into thumbnails so it can identify which of those is the best candidate for those illustrations, extract the transcript from YouTube, put everything together, and it even shows me a local preview here so I can approve it before it goes ahead and commits and then publishes that to datasette.io.

See, it says, "Want me to commit the day 18 calendar entry and transcript and push them to main, which deploys datasette.io?" I said yes, and it did that work for me.

![Later in the same session. Claude's summary of the day 18 transcript ends by asking "Want me to commit the day 18 calendar entry and transcript and push them to main, which deploys datasette.io?" Simon replies "yes". The next message says "Day 18 is live. The deploy succeeded, the calendar shows 18 open doors, each with a transcript link, and the new page and its images load."](/static/videos/day-19-how-datasette-io-works/frame-395.jpg)
*[6:35](https://www.youtube.com/watch?v=g3VUzwIihqU&t=395s) Approving the commit*

Part of the reason this works so well is that I iterated on it quite a bit at first and used that to build a [Claude skill](https://claude.com/skills). And here's that Claude skill here. This is a skill called `video-transcript-page`, and it turns YouTube videos into readable HTML pages with a whole bunch of guidelines about how to do that, where to put the folders, which files to read in.

![A text editor showing ~/.claude/skills/video-transcript-page/SKILL.md. The name is video-transcript-page and the description starts "Turn a YouTube video into a readable HTML page - a lightly edited transcript with well-chosen frames from the video placed where they are talked about, each with alt text and a timestamp link back into the video."](/static/videos/day-19-how-datasette-io-works/frame-410.jpg)
*[6:50](https://www.youtube.com/watch?v=g3VUzwIihqU&t=410s) The video-transcript-page skill*

But really here I'm taking advantage of the fact that Claude Fable 5.2 is excellent at video understanding. It knows how to use [FFmpeg](https://ffmpeg.org/). It knows how to use [yt-dlp](https://github.com/yt-dlp/yt-dlp) to download a video, can then use FFmpeg to split that into different thumbnails. And it can align that with a transcript that I create using [MacWhisper](https://goodsnooze.gumroad.com/l/macwhisper) to make sure that it's got the correct spelling of everything.

And it often corrects things further. It'll even sometimes say, "Hey, you've got a typo in the blog entry about this, but I fixed that for you in the transcript."

This has been working really well, and it means getting those full-page video transcripts up is very little work for me. And I feel confident in the content because the content comes from the transcript, which comes from the words that I've said out loud myself. So it has very few opportunities to hallucinate details or put words in my mouth that I didn't say at all.

So that's a tour of how datasette.io works today. If you want to learn more, all of the code is available at [simonw/datasette.io](https://github.com/simonw/datasette.io) on GitHub, and you can read [some of the article I've written about it](https://simonwillison.net/2021/Jul/28/baked-data/) for more details on how everything comes together.
