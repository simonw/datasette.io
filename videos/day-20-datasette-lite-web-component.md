---
title: 'The <datasette-lite> Web Component'
video_id: -UymVrp2UnA
duration: "4:27"
---

[Datasette Lite](https://lite.datasette.io/) is the version of [Datasette](https://datasette.io/), the Python web application, that runs entirely in the web browser using WebAssembly and [Pyodide](https://pyodide.org/). And today, I'm adding a new way to use Datasette Lite in the form of a web component.

So to clarify, previously Datasette Lite has always lived at [lite.datasette.io](https://lite.datasette.io/). And anyone can go there and load up data and start interacting with it. But if you wanted to self-host it, if you wanted to put it on your own website, you had to jump through a bunch of undocumented hoops.

![Datasette running in the browser at lite.datasette.io. The homepage lists 2 databases, 46 tables and 9 views, with a search box, filters for the fixtures and content databases and tables including repos with 202 rows and releases with 1,922 rows.](/static/videos/day-20-datasette-lite-web-component/frame-015.jpg)
*[0:15](https://www.youtube.com/watch?v=-UymVrp2UnA&t=15s) Datasette Lite at lite.datasette.io*

As of today, you can use this new web component instead. [Web components](https://developer.mozilla.org/en-US/docs/Web/API/Web\_components) work as custom HTML elements. Once you've loaded them, you can put an HTML tag, a `<datasette-lite>`, directly on your page to embed a full version of Datasette Lite right where you put that tag.

And this is [a little demo instance](https://lite.datasette.io/npm/) that also helps you build and configure that web component.

![A page titled Datasette Lite in a Web Component: "Choose your data sources, customize the preview and copy the HTML for your site." It reports Datasette 1.0a49, Python 3.14.2, started in 2.6s, requests to other hosts: 0. An embedded Datasette with no tables sits on the left. On the right are options for data sources (Load demo.db, Load example inline CSV, CSV or JSON URL), appearance (Hide header, Hide footer, Auto height, Custom CSS) and plugins.](/static/videos/day-20-datasette-lite-web-component/frame-040.jpg)
*[0:40](https://www.youtube.com/watch?v=-UymVrp2UnA&t=40s) Datasette Lite in a Web Component*

So on this page right now, we have `datasette-lite` and it's got `path="/"`, which tells it which page within Datasette should appear when the page first loads.

![The Embed HTML panel with a Copy to clipboard button. The HTML is a script tag with type="module" loading datasette-lite.js from unpkg.com/datasette-lite@0.1.0-alpha.3, followed by a datasette-lite element with path="/". Next to it is a JavaScript REPL that starts with const ds = document.querySelector('datasette-lite').](/static/videos/day-20-datasette-lite-web-component/frame-055.jpg)
*[0:55](https://www.youtube.com/watch?v=-UymVrp2UnA&t=55s) The HTML to embed it*

Let's add a demo database. I'm saying load `demo.db` and you can see it's updated the HTML here.

![With Load demo.db ticked, the embedded Datasette now shows the plants table in the demo database: 10 rows with common\_name, species, garden\_id, planted and height\_cm columns, starting with Artichoke, Meyer lemon and Nasturtium.](/static/videos/day-20-datasette-lite-web-component/frame-065.jpg)
*[1:05](https://www.youtube.com/watch?v=-UymVrp2UnA&t=65s) Loading demo.db*

So now it says `datasette-lite path=` and then `src=` and this is a URL to that demo database.

![The Embed HTML has changed. The datasette-lite element now has path="/demo/plants" and a src attribute with the URL to demo.db on unpkg.com. The Current page panel shows /demo/plants, reported by the component in a datasette-navigate event.](/static/videos/day-20-datasette-lite-web-component/frame-070.jpg)
*[1:10](https://www.youtube.com/watch?v=-UymVrp2UnA&t=70s) A src attribute pointing at the database*

And now we've got a demo database and everything within it works as if it's a full Datasette instance. You can browse tables, you can run SQL queries. All of that functionality is there.

![The embedded Datasette showing a custom SQL query, select \* from gardens, returning 3 rows: Kitchen plot in Half Moon Bay, Roof terrace in San Francisco and Allotment 14 in Brighton, each with a latitude and longitude.](/static/videos/day-20-datasette-lite-web-component/frame-085.jpg)
*[1:25](https://www.youtube.com/watch?v=-UymVrp2UnA&t=85s) Running a SQL query inside the component*

And all you have to do for that is to host your SQLite database on a URL that Datasette can access.

You don't even have to go that far. If we add the load example inline CSV, you see that we've got some CSV data directly on the page here.

![With Load example inline CSV ticked, the options show a table name of harvests and a CSV data box containing plant,picked,grams followed by four lines for Artichoke, Meyer lemon, Runner bean and Rhubarb. The embedded Datasette shows a harvests table with 4 rows in a database called data.](/static/videos/day-20-datasette-lite-web-component/frame-095.jpg)
*[1:35](https://www.youtube.com/watch?v=-UymVrp2UnA&t=95s) Inline CSV data*

And that's actually included in the HTML. You have a `datasette-lite` web component and within it is a script tag with `type="text/csv"`, a `data-table` attribute saying the name of the table, and then that CSV data just goes straight into the page.

![The Embed HTML now has a datasette-lite element with path="/data/harvests" that contains a script tag with type="text/csv" and data-table="harvests". Inside that script tag are the five lines of CSV. The JavaScript REPL next to it contains await ds.query('select \* from "harvests"', { database: "data" }).](/static/videos/day-20-datasette-lite-web-component/frame-105.jpg)
*[1:45](https://www.youtube.com/watch?v=-UymVrp2UnA&t=105s) The CSV inside the element*

And this block of HTML here is enough to have Datasette load up that table, import it into its own SQLite database and make the Datasette interface available around it.

Couple of other options that you have here, we can hide the header and hide the footer, and that trims it down there.

![Hide header and Hide footer are both ticked. The embedded harvests table now has no navigation bar above it and no "Powered by Datasette" footer below it, just the four rows and a Table schema link.](/static/videos/day-20-datasette-lite-web-component/frame-130.jpg)
*[2:10](https://www.youtube.com/watch?v=-UymVrp2UnA&t=130s) Hiding the header and footer*

If we do auto height, this sets up a little bit of extra JavaScript that sizes the iframe containing Datasette to be just the right height to fit that content.

You can add custom CSS. Let's do `color: red` on our `h1`s. That `h1` is now red. All of that goes into the HTML element as well. We now have `css="h1 { color: red }"` as one of those attributes that we're using here.

![The Embed HTML with every option applied. The datasette-lite element has path="/data/harvests", hide="header footer", autoheight="", css="h1 { color: red }" and service-worker="/datasette-lite/sw.js". A note below says "Auto height needs a service worker on your site. Save this line as /datasette-lite/sw.js", above a single importScripts() line that loads sw.js from unpkg.com.](/static/videos/day-20-datasette-lite-web-component/frame-150.jpg)
*[2:30](https://www.youtube.com/watch?v=-UymVrp2UnA&t=150s) The options as attributes*

One last feature which is potentially really useful is that the element on the page can also be interacted with with your own JavaScript.

So here what we've done is we've said `const ds = document.querySelector('datasette-lite')`. So we've grabbed a reference to that HTML element and now we can run code like `await ds.query()` and pass in a SQL query and it will return back a JSON object with the results of that query.

![The JavaScript REPL after running await ds.query('select \* from "harvests"', { database: "data" }). The result is an array of 4 objects, each with plant, picked and grams keys: Artichoke 410, Meyer lemon 655, Runner bean 320 and Rhubarb 900.](/static/videos/day-20-datasette-lite-web-component/frame-175.jpg)
*[2:55](https://www.youtube.com/watch?v=-UymVrp2UnA&t=175s) Running a SQL query from JavaScript*

So you can stick Datasette Lite on a page and then start doing SQL queries from your other pieces of JavaScript. There are events that you can listen to as well to do things like react to which page is being displayed. You can even hide the Datasette Lite interface entirely and just interact with it through this JavaScript API and build your own custom interfaces on top of it.

The Datasette Lite web component is now [published to npm](https://www.npmjs.com/package/datasette-lite). So you can `npm install` it into your own project and you can also reference it from CDNs like [unpkg.com](https://unpkg.com/), which is what we're doing in the web component builder here so that you can copy and paste things straight out.

![The datasette-lite package on npmjs.com, version 0.1.0-alpha.3, published 3 minutes ago. The README is headed Datasette Lite web component and has a section called Two-line embed from UNPKG. The install command is npm i datasette-lite and the repository is github.com/simonw/datasette-lite.](/static/videos/day-20-datasette-lite-web-component/frame-200.jpg)
*[3:20](https://www.youtube.com/watch?v=-UymVrp2UnA&t=200s) datasette-lite on npm*

And if you want to run Datasette Lite on your own site or even offline entirely without it talking to any other hosts on the internet, that all works as well.

I'll throw in one bonus feature. Datasette Lite supports plugins. So if you add [Datasette Charts](https://charts.datasette.io/), for example, and restart this demo, we'll now load up Datasette Lite with our inline CSV and it pulls in our charts plugin onto that page as well.

![The Plugins box now contains datasette-charts, above a Restart demo button. The Embed HTML below has gained install="datasette-charts" on the datasette-lite element.](/static/videos/day-20-datasette-lite-web-component/frame-230.jpg)
*[3:50](https://www.youtube.com/watch?v=-UymVrp2UnA&t=230s) Adding a plugin*

![The embedded harvests table after the restart, with its heading in red. Above the rows is a Suggested charts section from the Datasette Charts plugin, with a line chart per month of picked, another for average grams per month of picked, and a Build a chart option.](/static/videos/day-20-datasette-lite-web-component/frame-235.jpg)
*[3:55](https://www.youtube.com/watch?v=-UymVrp2UnA&t=235s) Datasette Charts running in the component*

That happens in the HTML. We have this `install="datasette-charts"`. That's a space separated list of plugins that you want to load. You can even load URLs to custom plugins that you host as Python wheels somewhere on the internet as well.

So this is [Datasette Lite's new web component](https://github.com/simonw/datasette-lite/blob/main/npm/README.md). It's fresh off the press. I've just got the first alpha out today and I'm really keen to see what people do with this and also to evolve this to fit other needs that people might have in embedding Datasette Lite in their own web applications.
