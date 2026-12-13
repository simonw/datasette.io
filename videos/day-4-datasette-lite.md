---
title: 'Datasette in WebAssembly using Datasette Lite'
video_id: NbAp4H3FQms
duration: "5:13"
---

[Datasette Lite](https://lite.datasette.io/) runs a Python web application, Datasette, entirely in the browser using WebAssembly and Pyodide. Let's just dive straight into a demo.

If I hit `lite.datasette.io`, you can see it loads a bunch of stuff and it gives me the full Datasette instance. This is Datasette just as you'd expect to see it if it was running on a server, except that every page load has this little fragment hash at the top. That's actually running entirely in your browser.

![The Datasette homepage running at lite.datasette.io, listing 2 databases, 44 tables and 9 views, with a search box and the fixtures and content databases.](/static/videos/day-4-datasette-lite/frame-015.jpg)
*[0:15](https://www.youtube.com/watch?v=NbAp4H3FQms&t=15s) Datasette running in the browser at lite.datasette.io*

There are a bunch of reasons to do this. Most notably, this means I don't have to run a server for quick demos of things. Everything here is being served from GitHub Pages and the PyPI CDN, which is really cool. But it also means we can do lots of very flexible things.

Let's load some custom data into Datasette Lite. If you scroll to the bottom of the page, there's a button that says "Load CSV". That takes URLs, so we're going to need the URL to a CSV file.

The R for Data Science TidyTuesday repository has a wonderful CSV from 2019 of the New York City Squirrel Census. A bunch of people went out into Central Park for a census of all of the squirrels. We can copy and paste that URL, the GitHub URL, into Datasette Lite and it will fetch that file and load it in.

![A Datasette Lite page headed Loading data. It has downloaded nyc\_squirrels.csv from raw.githubusercontent.com, 815 kB in 0.1 seconds, and is importing it into a table called nyc\_squirrels.](/static/videos/day-4-datasette-lite/frame-070.jpg)
*[1:10](https://www.youtube.com/watch?v=NbAp4H3FQms&t=70s) Fetching and importing the squirrel census CSV*

So now we have a table version of that CSV file, and we can do all of the usual Datasette things. We can facet by primary fur color, we can facet by highlight fur color, we can see were they kuking or foraging or eating, all of these different kinds of things.

![The nyc\_squirrels table with three facets applied: highlight\_fur\_color, primary\_fur\_color (Gray 2,473, Cinnamon 392, Black 103) and eating (FALSE 2,263, TRUE 760).](/static/videos/day-4-datasette-lite/frame-090.jpg)
*[1:30](https://www.youtube.com/watch?v=NbAp4H3FQms&t=90s) Faceting the squirrels by fur color and by whether they were eating*

So that's cool. But where things get really fun is that Datasette Lite can install plugins. There's actually a little "Manage plugins" menu here. I'm going to select the datasette-maplibre plugin, which is quite a new plugin for rendering stuff on a map.

![The Manage plugins dialog. No plugins are installed. The suggested plugins are datasette-charts, datasette-maplibre (ticked), datasette-search-all, datasette-render-markdown and datasette-pretty-json, with a box to add another plugin by name.](/static/videos/day-4-datasette-lite/frame-100.jpg)
*[1:40](https://www.youtube.com/watch?v=NbAp4H3FQms&t=100s) The Manage plugins dialog, with datasette-maplibre selected*

When that plugin kicks in, it notices the `lat` and `long` columns on here and it draws us a map. This is a map of all of those squirrels in Central Park, or 3,000 sightings that is.

![A map of Manhattan with blue numbered clusters of squirrel sightings running the length of Central Park.](/static/videos/day-4-datasette-lite/frame-120.jpg)
*[2:00](https://www.youtube.com/watch?v=NbAp4H3FQms&t=120s) The squirrel sightings clustered on a map of Central Park*

And of course I can say, you know what, I just want to see where the cinnamon squirrels were. And now we've got a map just of those cinnamon squirrels. We can even zoom in and click on an individual point to see the details of that squirrel that was seen there.

![The map zoomed in on the reservoir in Central Park, with individual blue points and a popup showing one squirrel's row: its lat, unique\_squirrel\_id 28I-AM-1013-01, hectare, shift and date.](/static/videos/day-4-datasette-lite/frame-125.jpg)
*[2:05](https://www.youtube.com/watch?v=NbAp4H3FQms&t=125s) Zoomed in, with the details for one squirrel*

Everything in Datasette Lite gets a URL. If you look at this URL here, it actually has that CSV file that we passed in, `?csv=`. It's got all of our facets that we set up. And somewhere over here we've got `install=datasette-maplibre`, so that's how this page knows to install that plugin.

![An overlay spelling out the page URL in large type: https://lite.datasette.io/?ref=main &csv=https%3A...nyc\_squirrels.csv &install=datasette-maplibre #/data/nyc\_squirrels? \_facet=primary\_fur\_color &\_facet=highlight\_fur\_color &\_facet=eating](/static/videos/day-4-datasette-lite/frame-135.jpg)
*[2:15](https://www.youtube.com/watch?v=NbAp4H3FQms&t=135s) The URL, broken into its parts*

But you can also do things like `?ref=main`. That will load the main version of Datasette, the current main branch on GitHub, and pull that in. So we can preview the very latest in whatever is going on with Datasette.

![The Loading Datasette progress page: loading Python (Pyodide), downloading simonw/datasette/main through a CORS proxy, downloading the CSV, installing Datasette 1.0a47 at a specific commit, installing datasette-maplibre 0.1a0, importing the CSV, then Starting Datasette.](/static/videos/day-4-datasette-lite/frame-160.jpg)
*[2:40](https://www.youtube.com/watch?v=NbAp4H3FQms&t=160s) Loading the main branch of Datasette from GitHub*

The latest feature that I haven't launched yet is that you can now do autocomplete search against the values for the filter columns. So this is a little upgrade that I've been applying, which is very nice, and we can preview it right here.

![The filter form on the nyc\_squirrels table, already filtered to highlight\_fur\_color = Cinnamon. A second filter on primary\_fur\_color has an autocomplete menu under its value box offering Gray 752 and Black 15.](/static/videos/day-4-datasette-lite/frame-173.jpg)
*[2:53](https://www.youtube.com/watch?v=NbAp4H3FQms&t=173s) Autocomplete for filter values, previewed from the main branch*

That `ref` will take commit hashes and branches and tags, so anything on Datasette's GitHub repository can now be previewed live in the browser. I'm using that in my pull requests to give people live demos of things I've been working on.

Datasette Lite can do a whole bunch of other stuff. If you click through to the documentation, there's a diagram showing how it works using service workers and web workers.

![A diagram from the Datasette Lite README titled What happens when you click a link in Datasette Lite. index.html holds an iframe and shell.js, which talk to sw.js, the service worker, and to webworker.js, a Web Worker running Pyodide with an ASGI bridge, the Datasette ASGI app and the SQLite databases.](/static/videos/day-4-datasette-lite/frame-200.jpg)
*[3:20](https://www.youtube.com/watch?v=NbAp4H3FQms&t=200s) How Datasette Lite works: a service worker and a web worker*

You can load different versions of Datasette and commits. You can even load different versions of SQLite. So if you say "I want SQLite 3.54.1", it'll pull in a compiled version of that SQLite, which is very useful for tracking down weird bugs and comparing different versions.

It accepts other forms of data. You can load in JSON data. It can handle Parquet files. You can even give it the full path to a SQLite database. So if, for example, we wanted to load in the classic fixtures database from `latest.datasette.io`, we can pass that as a URL.

It's important to know that these URLs only work for files that are configured with open CORS headers, but every file on GitHub and every file in a GitHub Gist is configured in that way. So I find that GitHub Gists are a really cheap way to share some data and then load that into Datasette Lite so that I can browse it there.

One last feature: you can sign in to Datasette Lite as the root user using `?root=1`. This simulates what it would be like if you were logged into a real Datasette server, so you get the ability to do things like edit and delete data.

![A confirmation dialog: Delete row 107914493 from repos? It names the row, datasette, warns This can't be undone, and has a ticked option to clear repo in 183 releases rows, with Cancel and Delete row, clear 183 references buttons.](/static/videos/day-4-datasette-lite/frame-272.jpg)
*[4:32](https://www.youtube.com/watch?v=NbAp4H3FQms&t=272s) Signed in as root, deleting a row*

It's important to realize that these edits will not last longer than your browser tab. The moment you close this browser tab, everything gets reset to zero. So this is useful for experimenting with things, but this isn't yet a tool that you can use to actually edit data and persist it anywhere. Although I've got some ideas about how I might support that in the future.

Datasette Lite very much stands on the shoulders of giants. The enabling technology for this is [Pyodide](https://pyodide.org/), this wonderful project that gives you a full Python distribution, compiled to WebAssembly, that works in the browser and works in Node.js as well.

![The Pyodide documentation at pyodide.org: Pyodide is a Python distribution for the browser and Node.js based on WebAssembly.](/static/videos/day-4-datasette-lite/frame-295.jpg)
*[4:55](https://www.youtube.com/watch?v=NbAp4H3FQms&t=295s) The Pyodide documentation*

So if you've never played with Pyodide before, Datasette Lite's a really fun example of the kind of things that that unlocks for us.
