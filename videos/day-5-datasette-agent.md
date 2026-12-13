---
title: 'Datasette Agent - an AI assistant for analyzing data in SQLite'
video_id: K3cf-0cBg9A
duration: "6:31"
---

[Datasette Agent](https://github.com/datasette/datasette-agent) is a plugin that adds an AI assistant to Datasette that helps you explore and analyze your data in SQLite.

For today's demo, I'm going to use the live hosted version at [agent.datasette.io](https://agent.datasette.io/). You can sign in with GitHub. This is just there to discourage abuse. And then we can either take a look at our data or we can click "Open Datasette Agent" to start using that.

![The agent.datasette.io homepage after signing in: a Datasette Agent banner with Docs on GitHub, Discord and Open Datasette Agent buttons, a yellow privacy notice saying this is a public demo, and a row of pinned apps.](/static/videos/day-5-datasette-agent/frame-015.jpg)
*[0:15](https://www.youtube.com/watch?v=K3cf-0cBg9A&t=15s) agent.datasette.io, signed in*

I'm running this one with GPT-6 Luna. It works with hundreds of different models from all sorts of different providers.

So let's start by asking a question: "List the tables". This is now going to call some tools. It's going to call the `list_databases_and_tables` tool, and it shows me here are the tables that it can work with. There's one about prices, there's a copy of my blog, we've got the content on the Datasette website, we've got some power plants.

![A chat in Datasette Agent. The message List the tables is followed by a list\_databases\_and\_tables tool call and a reply headed Tables by database, listing tables in the legislators, global-power-plants and content databases.](/static/videos/day-5-datasette-agent/frame-040.jpg)
*[0:40](https://www.youtube.com/watch?v=K3cf-0cBg9A&t=40s) The agent calls a tool to list databases and tables*

"Tell me something cool about power plants". You can ask very vague questions of it and let the models use their own judgment to figure out what's going on.

Oh, here we go. So it says the biggest plant in this dataset is the Three Gorges Dam in China, with a listed capacity of twenty-two and a half thousand megawatts. That's about 1.7 times the capacity of the next largest entry. That's kind of cool.

![The agent has run describe\_table and sql\_query tools, shown a five row table of power plants headed by Three Gorges Dam at 22500.0 MW, and replied that the Three Gorges Dam in China is the biggest plant in this dataset, about 1.7 times the capacity of the next-largest entry, Baihetan Dam.](/static/videos/day-5-datasette-agent/frame-065.jpg)
*[1:05](https://www.youtube.com/watch?v=K3cf-0cBg9A&t=65s) An answer to a deliberately vague question*

Now, it did this by running SQL queries. It described the table and then it ran this SQL query against it. And any time Datasette Agent runs a SQL query, you can click "View SQL query" and it will show you that query in the interface here. So we can see it just did a `select` so-and-so from power plants, ordered by capacity megawatts descending. That was how it got the five largest capacity power plants in the world.

![A side panel beside the chat titled Custom SQL query returning 5 rows. The formatted query selects name, country\_long, primary\_fuel, capacity\_mw and commissioning\_year from global-power-plants where capacity\_mw is not null, ordered by capacity\_mw descending, limit 5, with the result rows below.](/static/videos/day-5-datasette-agent/frame-095.jpg)
*[1:35](https://www.youtube.com/watch?v=K3cf-0cBg9A&t=95s) "View SQL query" opens the query in a side panel*

Now this instance of Datasette also has the [datasette-charts](https://datasette.io/advent\#2026-day-2) plugin installed, so I can say "show me that on a chart". And it will then go ahead, think for a little bit, and decide to do a capacity chart.

It puts the chart in the chat window, but I can click "Open in the chart builder" to see that chart opened in this side panel here. So here we go. This is a bar chart of those top five capacity power plants.

![A horizontal bar chart titled Total capacity\_mw by name in the chat, with Three Gorges Dam the longest bar at 22.5K. The same chart is open in the chart builder panel on the right, with controls for chart type, category, value, bar orientation and annotations.](/static/videos/day-5-datasette-agent/frame-120.jpg)
*[2:00](https://www.youtube.com/watch?v=K3cf-0cBg9A&t=120s) The chart in the chat, and opened in the chart builder*

OK: "show me a chart helping me understand global distribution of solar power". Let's see what this does.

Again, it thinks for a little bit, and you can click to expand its thinking. It called a tool called `suggest_charts` here, which gives it the same suggestions that you'd get when you browse Datasette directly.

And that's interesting, it decided to draw me a map. This is a map of the latitude and longitude, sized by total capacity, and it's filtered by primary fuel solar. So this is actually a really good answer to that question. It's showing me where in the world has the most solar energy going on. That's their combined capacity.

![A world map titled Map of latitude and longitude, sized by Total capacity\_mw, dotted with blue markers that cluster over Europe, India, China and the United States. The chart builder shows chart type Map, and a filter of primary\_fuel = Solar.](/static/videos/day-5-datasette-agent/frame-165.jpg)
*[2:45](https://www.youtube.com/watch?v=K3cf-0cBg9A&t=165s) A map of solar power plants, sized by capacity*

OK, that was really fun. "Now do nuclear". And let's see what it does for nuclear power plants.

So here we go. This is another chart, which is showing us the places with the most nuclear capacity. And straight away you can see that apparently South Africa is the only country in Africa that has a nuclear power plant.

![The same map now filtered to primary\_fuel = Nuclear, with far fewer markers, concentrated in North America, Europe and East Asia, and a single marker at the southern tip of Africa. The agent notes the map shows 198 plants.](/static/videos/day-5-datasette-agent/frame-190.jpg)
*[3:10](https://www.youtube.com/watch?v=K3cf-0cBg9A&t=190s) The same map for nuclear power plants*

Let's switch to something new. In fact, what we'll do is we'll start a new chat. I want to know about downloads of my software: "tell me about downloads of datasetet and related projects". I misspelt Datasette there. That probably won't matter.

It's describing a whole bunch of tables. It's found the stats table. And here we go. It's found a table of the number of downloads per week of all of these different projects that I track in this database. And without me even asking, it decided to show me a chart.

So this is pretty cool, right? Again, I can open the bigger version here. It's showing me that my csv-diff tool really took off in October and has been one of my most downloaded things. But there's also this weird thing where there's this gap in April.

![A line chart titled Total downloads per month by package, with lines for sqlite-utils, csv-diff, llm, datasette and shot-scraper. The csv-diff line climbs steeply towards October 2025, and every line drops to nothing for a stretch in spring 2026 before recovering.](/static/videos/day-5-datasette-agent/frame-240.jpg)
*[4:00](https://www.youtube.com/watch?v=K3cf-0cBg9A&t=240s) Monthly downloads by package, with an unexplained gap*

"Tell me why there is a gap in April / May". And again, it's thinking through. It's doing some more SQL queries to try and figure out what's going on.

It says the gap is in data coverage, not evidence downloads stopped. March has records every day. April has records that cut off on April the 6th, and the data then resumes on June the 3rd.

Now, I happen to know that I broke something. The collector that pulled in this data just wasn't running for that month. And it looks like it's figured that out for me. It says this is a collection or ingestion gap rather than a real drop in downloads.

![The agent explains that the gap is in the data coverage, not evidence that downloads stopped: March 2026 has records for all 31 days, April only for April 1-6, there are no records for any package from April 7 through June 2, and data resumes on June 3. It concludes this looks like a collection or ingestion gap.](/static/videos/day-5-datasette-agent/frame-265.jpg)
*[4:25](https://www.youtube.com/watch?v=K3cf-0cBg9A&t=265s) The agent works out that the gap is missing data*

I'll show you one more cool thing we can do with this. datasette-charts supports annotations, so I can say "Add that as an annotation to the chart". What it should do is bring up that chart that we had earlier, but this time it's calling `annotate_chart` to add an extra note to it.

Oh, it says "coverage gap" at the top. I'm going to say "do that as a shaded area". So what this should do is draw that again, but it should add a shaded area range across the chart.

And there it is. Look at this. That's an annotation that says no records from April the 7th to June the 2nd, 2026.

![The downloads chart redrawn in the chat with a grey shaded band across the gap, labelled No records Apr 7-Jun 2 (2026).](/static/videos/day-5-datasette-agent/frame-315.jpg)
*[5:15](https://www.youtube.com/watch?v=K3cf-0cBg9A&t=315s) The gap marked as a shaded area annotation*

Sure enough, we can click "Edit" here and see that annotation. I'm actually going to edit it to look like that. And my edits show up straight there as well.

![An Edit annotation dialog over the chart builder. Kind is Shaded range of month values, from 2026-04-07 to 2026-06-02, with the label edited to No records Apr 7th-Jun 2nd (2026), and a live preview of the chart alongside.](/static/videos/day-5-datasette-agent/frame-330.jpg)
*[5:30](https://www.youtube.com/watch?v=K3cf-0cBg9A&t=330s) Editing the annotation the agent created*

So that's the basics of Datasette Agent. I'll show you one last feature that I'm really keen on. I love being able to export and share my chats with people.

There's a little export button here. You can copy Markdown, and then if you paste that into a GitHub Gist and call it `shared.md`, this is something I can share with other people. It shows what I said, all of those SQL queries and tool calls that it made, and the replies I got. This is ready for me to go and share with somebody else.

![A GitHub Gist preview of the exported chat. A long list of collapsed items such as Tool call: describe\_table, Tool call: sql\_query, HTML widget: sql\_query and HTML widget: chart, followed by an Agent heading and the start of the reply about Datasette downloads.](/static/videos/day-5-datasette-agent/frame-360.jpg)
*[6:00](https://www.youtube.com/watch?v=K3cf-0cBg9A&t=360s) The exported chat as Markdown in a Gist*

Everything that you do with Datasette Agent is also recorded in Datasette's own internal database, so you can later analyze it using SQL queries and things like that as well.

So that's Datasette Agent. If you want to try it out yourself, go to [agent.datasette.io](https://agent.datasette.io/), sign in with GitHub and open it up here. Or you can read [the documentation](https://github.com/datasette/datasette-agent) for how to install it into your own Datasette environment and configure it to talk to one of the many language models it supports.
