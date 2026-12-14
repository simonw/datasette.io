---
title: 'shot-scraper video, to help agents make videos of their work'
video_id: jvSoHC_Phfg
duration: "6:37"
---

I'm going to demonstrate using my [shot-scraper](https://shot-scraper.datasette.io/) command-line tool to record a video demo of how something works.

![The shot-scraper documentation home page: "A command-line utility for taking automated screenshots of websites". A quick start shows pip install shot-scraper, shot-scraper install, then shot-scraper with a GitHub URL, above the screenshot that command produces.](/static/videos/day-13-shot-scraper-video/frame-005.jpg)
*[0:05](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=5s) The shot-scraper documentation*

If you haven't seen shot-scraper before, it's a little tool I wrote which lets you do this. I'm gonna say `shot-scraper` and then the URL to a page and it takes a screenshot and it saves it in a file on disk. So I can open that up in Preview and you can see we've got a nice big screenshot showing everything that's going on in that page.

![A terminal where shot-scraper was run against https://shot-scraper.datasette.io/en/stable/ and reported the screenshot it wrote. Preview is open on top showing that PNG: a full-length capture of the shot-scraper documentation page.](/static/videos/day-13-shot-scraper-video/frame-025.jpg)
*[0:25](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=25s) A screenshot taken with `shot-scraper`, open in Preview*

shot-scraper is built on top of the [Playwright](https://playwright.dev/) automation software, so it's actually running a full Chrome instance to get these screenshots. But the feature I added to shot-scraper this year is called [shot-scraper video](https://shot-scraper.datasette.io/en/stable/video.html), and this is a way of recording videos captured using that browser.

![The Recording videos page of the shot-scraper documentation. It says the shot-scraper video command records a WebM video from a YAML storyboard, and that storyboards describe the video as a sequence of scenes. An example storyboard.yml follows.](/static/videos/day-13-shot-scraper-video/frame-040.jpg)
*[0:40](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=40s) The Recording videos documentation*

And the way this works is via a storyboard file. And I happen to have one right here. This is a `storyboard.yml` file. It tells shot-scraper what to do. It says, visit this URL. Open it, set the viewport to these dimensions, show the cursor, wait until this text is available, and then do these various different steps.

![Terminal output of cat storyboard.yml. The file sets output: demo.webm, url: https://shot-scraper.datasette.io/en/stable/, a viewport of 1280 by 720, cursor: true and wait\_for: "text=Quick start", then lists scenes named Documentation home, Open installation docs and Search the docs, each with a list of steps such as click, wait\_for, screenshot and pause.](/static/videos/day-13-shot-scraper-video/frame-060.jpg)
*[1:00](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=60s) `cat storyboard.yml`*

So let's actually run this right now. I'm going to say `shot-scraper video`, and then `storyboard.yml`. It says "Recording video to demo.webm". Scene 1, "Documentation home", scene 2, "Open installation docs", scene 3, "Search the docs". "Video written". So you see that didn't take very long at all.

![Terminal showing shot-scraper video storyboard.yml. The output reads: Recording video to 'demo.webm', Scene 1: Documentation home, Scene 2: Open installation docs, Scene 3: Search the docs, Video written to 'demo.webm'.](/static/videos/day-13-shot-scraper-video/frame-080.jpg)
*[1:20](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=80s) Running `shot-scraper video storyboard.yml`*

If I open that `demo.webm` file, you can see it is indeed a four-second long video which starts there, types something in the search box. You see that little orange flash? That's because we've got the cursor enabled, and you see the results of running that search.

![The demo.webm video playing in Chrome, at 0:04 of 0:04. It shows the shot-scraper documentation with "authentication" typed into the sidebar search box and a Search Results page that found 10 matching pages.](/static/videos/day-13-shot-scraper-video/frame-095.jpg)
*[1:35](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=95s) The recorded `demo.webm` playing in a browser*

Now, a fun thing about shot-scraper video is that I have never written one of these storyboard files entirely by hand. Because the idea of this storyboard format is it's really easy for an agent to write for you. And in fact, if you run `shot-scraper video --help`, it outputs a lot of information for this help text. It tells you what the command does, what a storyboard is, gives you that example. It's actually the example I just ran for you there.

![Part of the shot-scraper video --help output, headed "Example storyboard.yml:". It is the same storyboard that was just run: output demo.webm, the shot-scraper documentation URL, a 1280 by 720 viewport, cursor true and scenes for the documentation home and the installation docs.](/static/videos/day-13-shot-scraper-video/frame-120.jpg)
*[2:00](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=120s) `shot-scraper video --help` includes an example storyboard*

And then it tells you what the top-level keys are and what can be done and all of this stuff. And the thing about this documentation is it's meant to be enough information that an agent that reads this instantly knows how to use the tool. So you can say to your agent, run `shot-scraper video --help` and then make me a video and it will do exactly that.

![More of the help output, headed "Actions for a scene's do: list:". It lists one example of each action: click, fill, type, press, scroll, pause, wait\_for, wait\_for\_url, open, js, screenshot, sh and python.](/static/videos/day-13-shot-scraper-video/frame-130.jpg)
*[2:10](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=130s) The help lists every action a scene can use*

Let's try that now. I'm firing up [Codex](https://developers.openai.com/codex/cli/) because I want to use the new GPT-6.3-Astra, and I'm going to say "Run shot-scraper video --help to learn about it." Then I'm going to say "Make me a video where you visit https://lite.datasette.io/ and wait for the fixtures table to show, then click on that, then run a SQL query and look at the results."

![The Codex terminal app running GPT-6.3-Astra ultra. After reading the help it says "I'm ready to use it." The next prompt reads: Make me a video where you visit https://lite.datasette.io/ and wait for the fixtures table to show, then click on that, then run a SQL query and look at the results.](/static/videos/day-13-shot-scraper-video/frame-175.jpg)
*[2:55](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=175s) The prompt, in Codex*

So that's a reasonably straightforward description. In this case it's going straight into it. It says, "I'll check how Datasette Lite loads the fixtures." It's already found my existing storyboard file, so that's giving it yet more reassurance that it understands how the system works. It's spotted "Datasette Lite lists fixtures as a database. Clicking it reveals an Open fixtures link. I'll follow that path and query roadside\_attractions, which has four rows that should fit together on screen."

![Codex output a minute and a half into the task. It reads: Datasette Lite lists fixtures as a database. Clicking it reveals an Open fixtures link. I'll follow that path and query roadside\_attractions, which has four rows that should fit together on screen. Above it is a completed check\_recording subagent with 15 tool calls.](/static/videos/day-13-shot-scraper-video/frame-198.jpg)
*[3:18](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=198s) Codex has worked out how the page behaves*

This is interesting, look. It's actually been taking screenshots as it works. We can spy on it here and see what it's been working on.

![A Finder window showing a temporary folder called lite-video.0Rzetk. It holds a Python file, explore.py, and about a dozen PNG screenshots with names such as database.png, editor.png, home.png, link.png, results.png and two.png, all created in the last few minutes.](/static/videos/day-13-shot-scraper-video/frame-210.jpg)
*[3:30](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=210s) The agent's temporary folder of screenshots*

This actually reveals an interesting thing about how these modern agents work. If you open `explore.py`, you'll see this is actually a little Python script it's written, which uses Playwright directly. Now, something which [Claude Code](https://claude.com/product/claude-code) and Codex and other modern agents are very likely to do. They all know Playwright already because it's turned into the sort of industry standard for browser automation.

![A Quick Look preview of explore.py, a short dense Python script. It imports sync\_playwright, launches Chromium with a 1440 by 810 viewport, goes to https://lite.datasette.io/, prints the text of each frame, looks for a link named fixtures, clicks it and saves screenshots along the way.](/static/videos/day-13-shot-scraper-video/frame-215.jpg)
*[3:35](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=215s) `explore.py`, a Playwright script the agent wrote for itself*

Which raises an interesting question for tool builders like myself. When I built shot-scraper video, back towards the beginning of this year, the agents weren't really doing this. They didn't really know how to run browser automations themselves. Now that they do, are the tools that we build to help them becoming obsolete? I nearly didn't make this video because I figured that the shot-scraper video command had already been obsoleted by the growing capabilities of the agent harnesses.

But the killer feature of shot-scraper video is still the storyboard format. The fact that you get a YAML file that defines the exact sequence used to record the video means that you can re-record that video at a later date when the UI design changes. Having a deterministic script for recording a video, I think, is still super useful as a way of documenting a project over the long run. And the fact that the agent will write these things for you is a huge time saver. So I'm still using shot-scraper video even as tools like Claude Code and Codex become very competent at recording videos without needing any additional assistance.

I may have made a mistake in running this in Ultra mode. This is the mode where it runs multiple subagents and it checks its own recording. So I think it made a video and it's watching the video itself to make sure that it's appropriate for the command. But look, here it is. It's running `shot-scraper video datasette-lite.yml`, and here is that `datasette-lite.yml` file. So this is the file that it has written based on my instructions.

![Part of datasette-lite.yml in a terminal. A scene named Open fixtures waits for a selector inside the Datasette Lite iframe and calls a pointAt() JavaScript helper. A scene named List roadside attractions from north to south clicks the SQL editor, presses ControlOrMeta+A and types 'select name, address, latitude, longitude' with a 38ms delay per key. A comment says: Dismiss CodeMirror's completion menu before each newline.](/static/videos/day-13-shot-scraper-video/frame-312.jpg)
*[5:12](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=312s) The `datasette-lite.yml` storyboard that Codex wrote*

Let's run it ourselves. I'm going to do `shot-scraper video datasette-lite.yml`. You can see it's waiting for Datasette Lite to load, which takes a little while. Opening that fixtures link, listing the roadside attractions from north to south, reading the results, and it's done.

![Terminal showing shot-scraper video datasette-lite.yml. The output reads: Recording video to 'datasette-lite.webm', Scene 1: Wait for Datasette Lite to load the fixtures database, Scene 2: Open fixtures, Scene 3: List roadside attractions from north to south, Scene 4: Read the four results, Video written to 'datasette-lite.webm'.](/static/videos/day-13-shot-scraper-video/frame-330.jpg)
*[5:30](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=330s) Running the new storyboard*

We'll open that up. And here it is. There's the video recording that. Once it's loaded, it clicks on the fixtures database. It clicks the Open fixtures link.

![The datasette-lite.webm video playing in Chrome. It shows the Datasette Lite home page, zoomed in: 2 databases, 46 tables, 9 views. The fixtures database is selected and an orange cursor dot sits on the Open fixtures link.](/static/videos/day-13-shot-scraper-video/frame-340.jpg)
*[5:40](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=340s) In the recording, the cursor clicks "Open fixtures"*

It types in `select name, address, latitude, longitude from roadside_attractions order by latitude desc`, clicks on Run SQL and there we have it. So we've now created a full video.

![Later in the same video: the fixtures database page showing "Custom SQL query returning 4 rows". The query selects name, address, latitude and longitude from roadside\_attractions ordered by latitude desc. The rows are the Burlingame Museum of PEZ Memorabilia, Winchester Mystery House, Bigfoot Discovery Museum and Mystery Spot, with the orange cursor next to the first latitude, 37.5793.](/static/videos/day-13-shot-scraper-video/frame-350.jpg)
*[5:50](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=350s) The query results at the end of the recording*

This is a `.webm` file. If you add `--mp4` here, it'll use [FFmpeg](https://ffmpeg.org/) to convert that finished video to MP4 for you. I often attach these to GitHub pull requests. They're a great way of helping document your work, and I love that you can get the agent to show you what it did.

![Terminal showing shot-scraper video datasette-lite.yml --mp4, which has started recording to 'datasette-lite.webm' and reached Scene 1: Wait for Datasette Lite to load the fixtures database.](/static/videos/day-13-shot-scraper-video/frame-362.jpg)
*[6:02](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=362s) Adding `--mp4`*

That's shot-scraper video. If you've not played with shot-scraper before, it can do a whole bunch of other useful things. It can save things as PDFs. It can take a scripted sequence of screenshots. And my favorite feature is it can also [scrape websites using JavaScript](https://shot-scraper.datasette.io/en/stable/javascript.html) directly. So you can say `shot-scraper javascript`, give the URL and an expression and it will go ahead, run that JavaScript, and return that data to you.

![The Scraping pages using JavaScript page of the shot-scraper documentation. One example runs shot-scraper javascript against https://datasette.io/ with an object literal holding document.title and the text of the .tagline element, and shows the JSON it returns with title and tagline keys.](/static/videos/day-13-shot-scraper-video/frame-392.jpg)
*[6:32](https://www.youtube.com/watch?v=jvSoHC_Phfg&t=392s) `shot-scraper javascript` in the documentation*

But yeah, check out shot-scraper. It's a really fun project.
