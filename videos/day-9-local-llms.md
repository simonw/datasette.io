---
title: 'Running local LLMs like Qwen inside Datasette to analyze data and build custom apps'
video_id: _cUd4W6HMXI
duration: "7:31"
---

I'm going to demonstrate a new plugin for Datasette that helps you run local models on your own computer that then run with [Datasette Agent](https://agent.datasette.io/) and can do useful things with your data.

The plugin is called [datasette-llama-server](https://github.com/datasette/datasette-llama-server). It uses [llama.cpp](https://github.com/ggml-org/llama.cpp), which has a very handy server implementation that can serve all sorts of useful local models.

![The datasette-llama-server README on GitHub. It says: Run local models with llama.cpp's llama-server inside Datasette, so that Datasette Agent can use them, followed by installation instructions.](/static/videos/day-9-local-llms/frame-000.jpg)
*[0:00](https://www.youtube.com/watch?v=_cUd4W6HMXI&t=0s) The `datasette-llama-server` README*

And this time we're going to run it with `uvx`, which means that we can run Datasette without having to install any of the bits and pieces first at all.

This is a one-liner: `uvx --with`, I'm using [datasette-llama-server-mac](https://github.com/datasette/datasette-llama-server-mac), which is my extra plugin that bundles the Mac build of `llama-server` so you don't have to compile or download anything else. We're going to say I want the `datasette-agent` plugin, we're going to run Datasette against my content database with the `--root` option and with an internal database as well.

![A terminal with the command: uvx --with datasette-llama-server-mac --with datasette-agent datasette content.db --root --internal internal.db](/static/videos/day-9-local-llms/frame-020.jpg)
*[0:20](https://www.youtube.com/watch?v=_cUd4W6HMXI&t=20s) The one-liner that runs everything*

So I run this, gives me a URL, paste that into Firefox, and we're in.

Now what this plugin does is add a new menu option called Local Model Server. And when you visit this, it tells you that there's a `llama-server` that it bundled with it now running.

![The Server section of the Local model server page. A Running badge with a build number and started just now, buttons for Stop when idle and Restart, and readings for generation speed, GPU load, model memory and prompts, above charts of tokens per second and GPU utilisation.](/static/videos/day-9-local-llms/frame-060.jpg)
*[1:00](https://www.youtube.com/watch?v=_cUd4W6HMXI&t=60s) The Local model server page, with `llama-server` running*

And I've got a few models installed already, but let's add a new one. I'm gonna want Qwen 3.5 4B. This is a very, very good small model that was released a few months ago. I can search for it against Hugging Face. This one looks good. The default quantization, the `Q4_K_M`, is usually a good option to go for.

![Search results for unsloth/Qwen3.5-4B-GGUF with a Quantization picker listing options from IQ2\_XXS at 1.5 GB to BF16 at 8.4 GB. Q4\_K\_M at 2.7 GB is selected and marked default. Below: Download size 3.4 GB, with Cancel and Install buttons.](/static/videos/day-9-local-llms/frame-075.jpg)
*[1:15](https://www.youtube.com/watch?v=_cUd4W6HMXI&t=75s) Choosing a quantization for Qwen 3.5 4B*

I'm going to click install here and Datasette will tell `llama-server` to install that model from Hugging Face. And we can see a progress bar where it's downloading here. There's also a handy disk space thing at the top because when I was testing this out I managed to run out of disk space.

![The Models section. A disk space bar shows 159.2 GB free of 2.0 TB. Below it unsloth/Qwen3.5-4B-GGUF is marked Downloading with a progress bar, a speed and a time estimate, a Pause button, and an Available to Datasette Agent toggle that is off.](/static/videos/day-9-local-llms/frame-090.jpg)
*[1:30](https://www.youtube.com/watch?v=_cUd4W6HMXI&t=90s) Download progress, with free disk space above*

And now the model's downloaded, we can make it available to Datasette Agent. And now if I return to the agent page, it's available in our menu, and as I showed in a previous video, we can use Manage LLMs now to say, you know what, let's just have that model, which makes the interface a little cleaner.

![The Datasette Agent page. The Model picker shows llama-server/unsloth/Qwen3.5-4B-GGUF:Q4\_K\_M, and the app menu is open with items including Datasette Agent, Manage LLMs and Local model server.](/static/videos/day-9-local-llms/frame-105.jpg)
*[1:45](https://www.youtube.com/watch?v=_cUd4W6HMXI&t=105s) The local model in Datasette Agent's model picker*

Here we go. Tell me about the database.

And just as we've seen with other models, it starts by listing databases and tables, it does some `describe_table` calls to figure out more about what's there in the information. And it's giving us an answer. It says it's the content database, appears to be a Datasette content management database. The tables, there are blog posts, users, repos. This is actually quite a decent starting point.

![A Datasette Agent chat using the Qwen3.5-4B model. The answer says this is the content database, which appears to be a Datasette content management database, then lists main content tables: blog\_posts, users, repos, news, tutorials and advent.](/static/videos/day-9-local-llms/frame-130.jpg)
*[2:10](https://www.youtube.com/watch?v=_cUd4W6HMXI&t=130s) Qwen 3.5 4B describes the database*

Most recent news? Because I know that there's a news table which it's just seen, and it's run a little SQL query here, and it's giving us a— I mean this isn't ideal. We've just seen the table. The smarter models know not to display a table to us when they've already shown us one. But it's doing what we asked it to do.

![The chat showing a table of news items by date, from Datasette 1.0a45 back to Datasette 0.65.2, followed by a summary: the latest news is from December 1st featuring Datasette 1.0a46, the first in an advent calendar series.](/static/videos/day-9-local-llms/frame-160.jpg)
*[2:40](https://www.youtube.com/watch?v=_cUd4W6HMXI&t=160s) The most recent news, shown as a second table*

Now, it's very important to know that these tiny models, the small models, this is a 4B, which I'm honestly astonished that it can do as well as it is, they are very prone to hallucinations. I've seen problems with these where if they return too much data, they'll stop reading the data halfway through and just make up the rest. So you have to be careful with these. But it does show that even this little, what, three gigabyte file is capable of running SQL and driving the Datasette Agent experience.

But let's try something a whole lot better. I actually installed this model earlier because I didn't want to wait for it to download. This is a 58GB model, Qwen4-35B-A3B. This one came out just last week. It's astonishingly capable.

I'm going to click the load button as well and actually load that model into memory. I'm running on a 128GB M5 MacBook Pro, so this model fits, you know, but this would not work on anything less than probably sixty-four gigabytes would have real trouble with this one. In this case it actually shows me a progress bar showing the amount of memory that the model has been loaded into, which is quite useful.

![The card for unsloth/Qwen4-35B-A3B-GGUF Q4\_K\_M, 58.8 GB with a 1,048,576 context. It is marked Loading, with a Memory bar reading 35.7 of 128 GB and the text Loading the model into memory. Its Available to Datasette Agent toggle is on.](/static/videos/day-9-local-llms/frame-215.jpg)
*[3:35](https://www.youtube.com/watch?v=_cUd4W6HMXI&t=215s) Loading Qwen4-35B-A3B into memory*

And now we're up and running. Let's add that to our list of available models. There we go. And I'll set that as the default as well.

Okay, so now when we go to Datasette Agent, we're gonna start one with this new model. Tell me about stats for Datasette downloads. I know that we've got a stats table in here and I know that it tracks Datasette downloads over time. Let's see if it can tell me anything about that.

And yeah, it found the table. It's run that SQL query. Now it's telling us that it tracks daily PyPI downloads from 2024 to 2026. Oh, interesting. It seems to have misunderstood me. I wanted just the Datasette ones, but because this is a Datasette website, it's given me summaries of some of the others as well.

![A chat using the Qwen4-35B-A3B model, answering tell me about stats for datasette downloads. A table of top packages by total downloads lists sqlite-utils at 16.4M, csv-diff at 10.5M, llm, datasette at 4.2M and shot-scraper, followed by key observations.](/static/videos/day-9-local-llms/frame-260.jpg)
*[4:20](https://www.youtube.com/watch?v=_cUd4W6HMXI&t=260s) Qwen 4 summarizes every package, not just Datasette*

Just the Datasette package. We can spy on the query that it's running, and sure enough, it's doing the month, sum of downloads where `package = 'datasette'`. That's exactly what we want it to do. And the nice thing about Datasette Agent is any query it runs, you can click View SQL query to actually see that query in the panel here as well.

![The chat with a side panel open on the content database, showing a custom SQL query returning 25 rows: select substr(date,1,7) as month, sum(downloads) as total, average and maximum daily downloads from stats where package = 'datasette' group by month. The results table is below.](/static/videos/day-9-local-llms/frame-285.jpg)
*[4:45](https://www.youtube.com/watch?v=_cUd4W6HMXI&t=285s) View SQL query opens the query in a panel*

Now this is impressive. It noticed the data gap. It noticed that May 2026 is missing entirely. And says it may reflect a collection issue. That's exactly right.

Let's try something a tiny bit more challenging. I'm going to restart the server. This time I'm gonna add `--with datasette-apps`. Here we go. Copy and paste in that URL again. Now I'll say build an app showing the stats for the datasette package. It should now have the [datasette-apps](https://github.com/datasette/datasette-apps) tools available to it, which allow it to build a little HTML and JavaScript application directly in Datasette. So now we're testing if Qwen4-35B running on my laptop is smart enough to generate HTML and JavaScript that can talk to Datasette.

The reason it was so slow to start there is that it actually stopped and then restarted `llama-server`. So it was reloading that model, because we'd restarted the server. We can spy on what it's doing and it is indeed calling `app_create`, and that's HTML that it's outputting. So it's constructing that application right now.

![The chat after the prompt build an app showing the stats for datasette package. Tool calls app\_list and app\_links are followed by an expanded app\_create call whose request contains the HTML and CSS of a page titled Datasette download stats.](/static/videos/day-9-local-llms/frame-340.jpg)
*[5:40](https://www.youtube.com/watch?v=_cUd4W6HMXI&t=340s) The `app_create` tool call, with the app's HTML*

Okay, and it's done. We can click View app to see if the app works. We're actually getting an error. It says "missing ) after argument list".

![The app panel beside the chat. A yellow box reports 1 error, a javascript-error: missing ) after argument list. Below it the app, Datasette — PyPI download stats, shows only Loading and tabs for Daily and Monthly.](/static/videos/day-9-local-llms/frame-350.jpg)
*[5:50](https://www.youtube.com/watch?v=_cUd4W6HMXI&t=350s) The first attempt fails with a JavaScript syntax error*

The good news is it can debug the app itself. There's an `app_debug` tool that it's running, which it can use to try and determine if the application loaded correctly. And as you can see, it's getting back that syntax error. It's being told that there's that error on line number 780. So now it's fixing itself. It's calling `app_str_replace` to try and fix up that bug. That's been applied. It's running its debug command again. Still got that syntax error.

Well, that's interesting. It looks like it's given up on that one and it's trying to create a new one from scratch. I wonder if we're going to get something that works out of this. And here's its second attempt. And this time, it worked. Look at this. We now have PyPI download stats with a chart. It had to build its own charting library because I didn't give it one. And the top 10 days, with the number of downloads for those days as well.

![The second app, working, beside the chat. Four summary figures read 4,222,537, 6,049, 14,562 on 2026-11-25 and 7,574, above a line chart of daily downloads from November 2024 to December 2026. A Top 10 days table below starts with 2026-11-25 at 14,562 downloads.](/static/videos/day-9-local-llms/frame-390.jpg)
*[6:30](https://www.youtube.com/watch?v=_cUd4W6HMXI&t=390s) The second attempt works: a chart and a Top 10 days table*

Now, admittedly, it did take it two turns and it probably ran for about 10 minutes trying to work through this. This is the disadvantage of these local models that can run on your machine. But I think the fact that I can run a local model that is capable enough to both run SQL queries and then build an HTML and JavaScript application to render that data, I think that's pretty extraordinary. And I'm very excited to see what comes next in the Qwen4 model family. I have a feeling there are more improvements still to come.

So that's the combination of datasette-apps, datasette-agent, and datasette-llama-server, with the ability to run these local models. If you've got a beefy machine, you can get a very impressive local model experience these days.

And I'm particularly excited about the applications of this for sensitive data that people really don't want leaving their machines. I could run this entire demo on an air-gapped machine. The internet is not needed for any of this once you've got the models installed.
