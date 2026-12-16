---
title: 'Using Fly Sprites as a sandboxed code execution environment for Datasette Agent'
video_id: qYDOK5alwy8
duration: "3:48"
---

I've been exploring adding sandboxed code execution to my [Datasette Agent](https://agent.datasette.io/) plugin for [Datasette](https://datasette.io/). And today I'm releasing a plugin that builds on the brand new [Sprites 2.0](https://fly.io/blog/sprites-2/), which Fly.io released earlier today in general availability.

![The Fly blog post titled Sprites 2.0, by Daniel Botha, with a purple and green illustration of a city. It begins: In just a few days, it will be a year since we revealed our computers-for-agents ambitions with the launch of Sprites.](/static/videos/day-15-fly-sprites/frame-010.jpg)
*[0:10](https://www.youtube.com/watch?v=qYDOK5alwy8&t=10s) The Sprites 2.0 announcement on the Fly blog*

Let's dive straight into a demo. I'm running Datasette with the [datasette-agent-sandbox-sprites](https://github.com/datasette/datasette-agent-sandbox-sprites) plugin.

![A terminal running uvx --with datasette-agent-sandbox-sprites datasette --root --secret 1 data.db --internal internal.db -s plugins.datasette-agent-sandbox.allow\_inserts true. Below it is the server log, with Uvicorn running on http://127.0.0.1:8001.](/static/videos/day-15-fly-sprites/frame-020.jpg)
*[0:20](https://www.youtube.com/watch?v=qYDOK5alwy8&t=20s) Starting Datasette with the plugin, using `uvx --with`*

Here's my instance. I've got a database with a few test tables in. I'm going to open up Datasette Agent.

![The Datasette homepage for a database called data with 3 tables. It has a search box, a Datasette Agent box reading "Ask a question about your data", and a list of tables including observations and species.](/static/videos/day-15-fly-sprites/frame-024.jpg)
*[0:24](https://www.youtube.com/watch?v=qYDOK5alwy8&t=24s) The Datasette instance, with Datasette Agent on the homepage*

Let's start with one of the most promising uses for these sandbox code environments. We're going to import some data from the internet. So this is my blog. I've got an Atom feed, which I'm going to copy in. I'm going to say "fetch `https://simonwillison.net/atom/everything/` and load it into a new table".

![The Datasette Agent page with the prompt "fetch https://simonwillison.net/atom/everything/ and load it into a new table". The model menu is set to gpt-6-luna, next to a Start chat button.](/static/videos/day-15-fly-sprites/frame-040.jpg)
*[0:40](https://www.youtube.com/watch?v=qYDOK5alwy8&t=40s) Asking for the Atom feed to be loaded into a table*

It checks what databases are available first. Now, it's instantly realized that it's going to need internet access, so it's requesting access to that `simonwillison.net` host. You have to allow access to hosts so rogue code can't leak your data off to some attacker somewhere.

![A chat showing a request\_internet\_access tool call that is waiting, with a dialog: Allow internet access to these hosts only? Hosts: simonwillison.net. All processes in this sandbox could send data, including previously copied databases, to these hosts. This replaces previous access until disabled. There are Yes and No buttons.](/static/videos/day-15-fly-sprites/frame-045.jpg)
*[0:45](https://www.youtube.com/watch?v=qYDOK5alwy8&t=45s) The agent has to ask before the sandbox can reach a host*

We approved it, and it straight away started running code in our new sandbox. It's actually provisioned itself a Fly sandbox under the hood, and it fetched the XML, wrote itself a little parser using [ElementTree](https://docs.python.org/3/library/xml.etree.elementtree.html).

![The chat showing a Python script that imports xml.etree.ElementTree, parses /tmp/feed.xml and prints details of the first entries. The output says exit code 0 and entries 30, followed by the title, link, dates and categories of a blog entry.](/static/videos/day-15-fly-sprites/frame-065.jpg)
*[1:05](https://www.youtube.com/watch?v=qYDOK5alwy8&t=65s) Parsing the feed with ElementTree, inside the sandbox*

And what it chose to do here is interesting. It loaded it into a SQLite database file of its own. And now it's calling a tool to add that database. So it's got a `simonwillison_atom.sqlite` file. If I say yes, it'll mount it to Datasette.

![A mount\_sandbox\_database tool call that is waiting, with a dialog: Add this database to Datasette? Sandbox file: simonwillison\_atom.sqlite. Name: simonwillison\_atom. This private, read-only copy is temporary. It disappears when the Datasette server stops. There are Yes and No buttons.](/static/videos/day-15-fly-sprites/frame-075.jpg)
*[1:15](https://www.youtube.com/watch?v=qYDOK5alwy8&t=75s) Adding the new SQLite database to Datasette*

We have a brand new SQLite database we can open up in this instance. And here we are. Here's `feed_entries`, and this is all of that data from my RSS feed, which has been imported into Datasette for us.

![The chat on the left and a feed\_entries table on the right, with a padlock icon and 30 rows. Suggested facets are published, updated, feed\_updated and categories. The first rows are blog entries titled Quoting Claude Model 4 and PSF Fundraiser campaign.](/static/videos/day-15-fly-sprites/frame-085.jpg)
*[1:25](https://www.youtube.com/watch?v=qYDOK5alwy8&t=85s) The `feed_entries` table, opened in a panel beside the chat*

And we can do things like facet by categories and see all of the stuff that's tagged YouTube, and all of those usual Datasette things are now available in this interface.

![The feed\_entries table filtered to 8 rows where categories contains "youtube". The categories facet lists youtube 8, datasette 6, ai 3 and datasette-agent 3. In the chat the agent says it loaded the Atom feed into a new feed\_entries table with 30 entries.](/static/videos/day-15-fly-sprites/frame-100.jpg)
*[1:40](https://www.youtube.com/watch?v=qYDOK5alwy8&t=100s) Entries tagged `youtube`, using a facet on categories*

Let's try something a bit more advanced. I'm going to start a new agent session. I'm going to say "send `data.db` to the sandbox and find ways to clean up the observations data".

So this is going to use a different tool where it'll fire up a brand new sandbox. We get one sandbox per conversation. It's going to send selected tables to the sandbox. So it's sending a copy of that observation database into that sandbox where it can then be manipulated with Python and Bash and things.

![A send\_database\_to\_sandbox tool call that is waiting, with a dialog: Send selected tables to the sandbox? Database: data. Tables: observations. The mouse pointer is over the Yes button.](/static/videos/day-15-fly-sprites/frame-125.jpg)
*[2:05](https://www.youtube.com/watch?v=qYDOK5alwy8&t=125s) Approving a copy of the `observations` table*

So it's done that. And incidentally, we can go to this Agent Sandboxes menu, see a list of those Sprites that are working. We can see that there's that first Sprite, which was allowed some access to `simonwillison.net`, and the second one is offline. It doesn't have network access to do anything additionally. We've got those Sprite IDs as well.

![The Agent Sandboxes page, which says sandboxes expire after 7 days of chat inactivity. A table lists two conversations, both with the sprites backend. The one cleaning up the observations data has its network set to Offline, and the one fetching the Atom feed has simonwillison.net. Each has a ds-agent ID, last activity and expiry times and a Delete link.](/static/videos/day-15-fly-sprites/frame-140.jpg)
*[2:20](https://www.youtube.com/watch?v=qYDOK5alwy8&t=140s) The Agent Sandboxes page*

And if we go to the Fly.io dashboard, we can see the Sprites that we've got running listed in this interface as well.

![The Sprites page of the Fly.io dashboard. It shows 12 Sprites in total, 1 running, 0 warm and 11 cold, in a list of names that all start with ds-agent.](/static/videos/day-15-fly-sprites/frame-155.jpg)
*[2:35](https://www.youtube.com/watch?v=qYDOK5alwy8&t=155s) The same Sprites in the Fly.io dashboard*

So here we go. It's done a bunch of analysis. It found the rows. It's suggesting various cleanup operations it could perform.

![The agent's reply, a bulleted list: standardize blanks as missing values, since several text fields use empty strings rather than NULL; review unused or empty columns such as sound\_url; handle missing coordinates and accuracy separately; and preserve date meaning when standardizing timestamps. Each point includes row counts.](/static/videos/day-15-fly-sprites/frame-165.jpg)
*[2:45](https://www.youtube.com/watch?v=qYDOK5alwy8&t=165s) Suggested cleanup operations*

"Clean those up. Send me the data." And this is kicking off a whole bunch of new operations that again are running over there in our Fly sandbox. And actually it wrote us a CSV file that we can download. It also wrote us a SQLite database.

![The chat showing part of a Python script that trims text values, turns whitespace-only text into NULL and drops columns that are entirely missing. Below it are two sandbox\_export\_file tool calls with links to observations\_cleaned.csv and observations\_cleaned.sqlite.](/static/videos/day-15-fly-sprites/frame-175.jpg)
*[2:55](https://www.youtube.com/watch?v=qYDOK5alwy8&t=175s) Cleaned data to download, as CSV and as SQLite*

"Attach that database." There we go. Now it's saying "Add this database to Datasette". We'll do that and we'll get mounted back in again. Here we have our observations cleaned table that it's created for us with those modifications that it made.

![The chat on the left, showing the Python script that wrote observations\_cleaned.sqlite, and the resulting observations table on the right with a padlock icon, 10,000+ rows and a long list of suggested facets.](/static/videos/day-15-fly-sprites/frame-188.jpg)
*[3:08](https://www.youtube.com/watch?v=qYDOK5alwy8&t=188s) The cleaned `observations` table, back in Datasette*

So as you can see, this is all still pretty early. I'm still iterating the prompts to make sure the models can use these new tools in the most effective way possible. But I think this is a very promising starting point for having Datasette Agent able to run arbitrary code safely in a sandboxed environment and use that to update data and send it back to Datasette.

Also, notably, the key plugin here is actually called [datasette-agent-sandbox](https://github.com/datasette/datasette-agent-sandbox), and it's a generic plugin that can have multiple backends attached to it.

![The GitHub README for datasette-agent-sandbox. It says: Give Datasette Agent a Linux sandbox for each conversation. Use Bash and Python to clean a copy of selected tables, return a new SQLite database, generate downloadable files or read live rows with a temporary ds command. An Installation section and a Try it with Fly Sprites 2 section follow.](/static/videos/day-15-fly-sprites/frame-220.jpg)
*[3:40](https://www.youtube.com/watch?v=qYDOK5alwy8&t=220s) The README for `datasette-agent-sandbox`*

Fly Sprites is the first one that I've built. I've also started experimenting with other forms of sandboxing that can plug into that same set of tools.
