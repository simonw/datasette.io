---
title: 'Using OpenTelemetry Traces in Datasette to fix slow SQL'
video_id: 37mhB09h6E4
duration: "6:27"
---

*Today's video is presented by [Alex Garcia](https://alexgarcia.xyz/).*

[Datasette](https://datasette.io/) now has [OpenTelemetry built in](https://docs.datasette.io/en/latest/internals.html\#opentelemetry) and we are going to use it today to debug a slow application.

Here we are running Datasette. This is a flights database with around 7 million flights in it for about a year's worth of data in the United States. What we have here is I have a dashboard that visualizes all the different flights on here. So once this loads there is a map. You can click on an airport, San Francisco for an example. You can see the most common flights to a different airport, longest delays, airlines that use it, all that stuff.

![A browser window in front of a terminal running Datasette. The page is headed San Francisco International Airport (SFO), with a map of the United States showing lines from San Francisco to other airports and a tooltip reading "PBG - Plattsburgh International Airport, 405 departures, Click for its report". Below are Longest delays and Airlines panels.](/static/videos/day-22-opentelemetry-traces/frame-020.jpg)
*[0:20](https://www.youtube.com/watch?v=37mhB09h6E4&t=20s) A flights dashboard built as a Datasette plugin*

The problem is that this is really slow. I can click on it to get a new airport, and you can tell right away that it's a few seconds in between each one.

![The same dashboard, now headed Rapid City Regional Airport (RAP), with the map and the panels below it faded out while the new data loads.](/static/videos/day-22-opentelemetry-traces/frame-035.jpg)
*[0:35](https://www.youtube.com/watch?v=37mhB09h6E4&t=35s) Each click takes a few seconds*

This is a Datasette plugin, so it's HTML and JavaScript. And the backend data comes from SQL queries executing within Datasette. So, it's making a request back to the Datasette server, running some SQL, and each of those SQL queries take a few seconds.

Now, normally this is a little bit hard to debug. You can imagine you could go open up the network tab, see which HTTP request takes a long time, try to figure it out from there, maybe add a few print line or debug statements to figure out what's going slow. Or you can use Datasette's new OpenTelemetry that could be built in as plugins.

So, what we have here is this Datasette instance is also running from the terminal command that we were running before. This is running a Datasette plugin called [datasette-otel-viewer](https://github.com/datasette/datasette-otel-viewer). And what this does is that it will add a new OpenTelemetry option in your menu item for admins only where you can look at all the different traces, metrics, queries, HTTP requests that Datasette's OpenTelemetry support gives you to see what's really going slow.

![An OpenTelemetry page in Datasette: "The traces and metrics this Datasette instance records about itself, stored in the otel database." Cards link to Traces (49 traces, 1,031 spans), HTTP endpoints (41 requests), SQL queries, Spans and Metrics.](/static/videos/day-22-opentelemetry-traces/frame-090.jpg)
*[1:30](https://www.youtube.com/watch?v=37mhB09h6E4&t=90s) The OpenTelemetry page added by datasette-otel-viewer*

So what we're going to do, we're going to look at our HTTP endpoints and see which ones are running slow.

![The HTTP endpoints page: one row per endpoint with Requests, Errors, p50, p95, Max and Last seen columns. GET /{database}/{table}\[.{format}\] has 26 requests with a p50 of 377.0 ms, a p95 of 4479.4 ms and a max of 4779.6 ms. The other endpoints are all under 70 ms.](/static/videos/day-22-opentelemetry-traces/frame-100.jpg)
*[1:40](https://www.youtube.com/watch?v=37mhB09h6E4&t=100s) HTTP endpoints*

We can see that most recently, if we go and click this to re-trigger it, we could see the most recent queries here have been very slow.

![The Traces page, filtered to HTTP requests for that route. Each row has a trace ID, a root span such as GET /flights/airport\_worst.json or GET /flights/airport\_carriers.json, the service datasette, HTTP 200, 17 spans and a duration. The most recent took 3150.4 ms.](/static/videos/day-22-opentelemetry-traces/frame-115.jpg)
*[1:55](https://www.youtube.com/watch?v=37mhB09h6E4&t=115s) The most recent traces*

So here this endpoint, `airport_worst`. So this is a specific request to our server. This is an example of a trace within OpenTelemetry. The way to read this is on the left hand side over here is the start of a trace or of a span. So in this case this is the start of our HTTP request and on the right hand side is the end of it.

![A trace for GET /flights/airport\_worst.json: 4779.6ms total, 17 spans. A waterfall shows the request as a bar across the full width, a group of seven db.query spans taking 11.0ms, then a db.query span of 4766.3ms containing a db.query.execute span of 4457.6ms.](/static/videos/day-22-opentelemetry-traces/frame-125.jpg)
*[2:05](https://www.youtube.com/watch?v=37mhB09h6E4&t=125s) A trace for one slow request*

This HTTP request took around 4.7 seconds, very slow, and that is because of all the queries that it runs in here. Actually Datasette runs quite a number of SQL queries when something starts, usually for permission checks, but those aren't the slow ones. Those are less than 1 millisecond.

![The waterfall with the group expanded: seven pairs of db.query and db.query.execute spans taking between 25.1 microseconds and 6.58ms, followed by the db.query span of 4766.3ms.](/static/videos/day-22-opentelemetry-traces/frame-147.jpg)
*[2:27](https://www.youtube.com/watch?v=37mhB09h6E4&t=147s) The other queries are fast*

We can see that the real SQL killer here is this 4.4 second SQL query right here which we can debug using this debug viewer, see the exact SQL that's being ran and use this as a starting point to figure out why things are going slow.

![Details for the slow span next to the waterfall: db.namespace flights, db.operation.name SELECT and db.query.text holding the SQL, which selects w.date, w.carrier, w.flight\_number, w.dest, w.dep\_delay and airports.city, with a subquery that selects prev.origin from flights prev where prev.tail\_number = w.tail\_number.](/static/videos/day-22-opentelemetry-traces/frame-160.jpg)
*[2:40](https://www.youtube.com/watch?v=37mhB09h6E4&t=160s) The SQL for the slow span*

Ideally, you don't have to do this. Your agent can also access your traces and metrics and figure out what's going slow. And also once you find a slow SQL query that's running, you can give it to an agent or use SQLite analyzer to figure out why it's going so slow.

But in this case, this query that's lasting a few seconds per airport, this can all be fixed with two indexes in SQLite. So we're going to create two indexes on our flights table. Again, 7 million rows, quite a lot of data, but with the right indexes, it can make things much quicker. So we're going to run this. This is creating an index on the tail number and origin column specifically in our flights database.

![A SQLite 3.54.1 shell open on flights.db with two statements: create index flights\_tail on flights(tail\_number, date, sched\_dep); and create index flights\_origin on flights(origin, dep\_delay, cancelled, sched\_dep, dest, carrier);](/static/videos/day-22-opentelemetry-traces/frame-195.jpg)
*[3:15](https://www.youtube.com/watch?v=37mhB09h6E4&t=195s) Creating two indexes*

And once we go back to the application, try clicking around. It is much faster now, much snappier. And we can even go back here, check out the traces for our OpenTelemetry items that we have. And we can see now it's around 16 milliseconds. So down from 4.4 seconds to 16 milliseconds from those index statements that we created.

![The Traces page again. The newest trace, GET /flights/airport\_worst.json, took 16.8 ms and GET /flights/airport\_carriers.json took 22.5 ms.](/static/videos/day-22-opentelemetry-traces/frame-215.jpg)
*[3:35](https://www.youtube.com/watch?v=37mhB09h6E4&t=215s) 16.8 ms after the indexes*

And now we can see here all the different SQL queries which take longest. All much easier to do thanks to Datasette's built-in OpenTelemetry.

![The waterfall for the 16.8ms request. The slowest span is now a db.query.execute of 4.84ms, and the db.query spans are short bars stepping across the timeline.](/static/videos/day-22-opentelemetry-traces/frame-225.jpg)
*[3:45](https://www.youtube.com/watch?v=37mhB09h6E4&t=225s) The trace for the fast request*

Now, if you've used [OpenTelemetry](https://opentelemetry.io/) before, you know it's a giant ecosystem that's fairly scary. There's built-in Python instrumentation, OpenTelemetry SDK, Honeycomb, Datadog, so many different services out there. But for Datasette OpenTelemetry specifically, we do have a few Datasette plugins you can use to make it easier.

The one I was showing off today, [datasette-otel-viewer](https://github.com/datasette/datasette-otel-viewer), is freely available, open source. This gives you the nice UI within Datasette to look at these traces. What this does is that all your traces, spans, metrics are saved into a SQLite database and exposed through Datasette and adds a few new UI elements on top. So that way you could visualize those traces as well. There are other systems like desktop viewer or Honeycomb you could use as well, but this one is built into Datasette.

![The datasette-otel-viewer README on GitHub, showing a screenshot of its Traces page with rows for GET /demo/plants, GET /demo/plants.json, POST /demo/-/query, datasette.startup and datasette\_cron.run.](/static/videos/day-22-opentelemetry-traces/frame-265.jpg)
*[4:25](https://www.youtube.com/watch?v=37mhB09h6E4&t=265s) datasette-otel-viewer*

We also have [datasette-otel-otlp-exporter](https://github.com/datasette/datasette-otel-otlp-exporter). OTLP specifically is a data format that a lot of these monitoring companies use. So if you use something like [Honeycomb](https://www.honeycomb.io/) or [Jaeger](https://www.jaegertracing.io/) or [Grafana Cloud](https://grafana.com/products/cloud/), this plugin will just get that data, export it in that special format to any third-party service or any HTTP endpoint if that's what you use for OpenTelemetry data.

![The datasette-otel-otlp-exporter README: "Send Datasette's builtin OpenTelemetry traces to any OTLP backend: Jaeger, Grafana Cloud, Honeycomb, an OpenTelemetry Collector, and so on." It says the plugin requires Datasette 1.0a41 or higher and is installed with uv add datasette-otel-otlp-exporter.](/static/videos/day-22-opentelemetry-traces/frame-285.jpg)
*[4:45](https://www.youtube.com/watch?v=37mhB09h6E4&t=285s) datasette-otel-otlp-exporter*

And we also have [datasette-otel-file-exporter](https://github.com/datasette/datasette-otel-file-exporter). So a lot of these services can get very expensive, from dozens to hundreds or even thousands of dollars per month for data that you don't really need that often. So one option that you could do with datasette-otel-file-exporter is that you can export these OpenTelemetry traces into JSON or Parquet files either on your file system or in an S3 bucket somewhere. That makes it much cheaper.

![The datasette-otel-file-exporter README: "Export Datasette's builtin OpenTelemetry data into NDJSON or Parquet files, to the disk or to S3." It explains that many tools that read OTel data can be expensive or impractical to run for small Datasette deployments, and that this plugin saves OTel data cheaply to your filesystem or S3.](/static/videos/day-22-opentelemetry-traces/frame-305.jpg)
*[5:05](https://www.youtube.com/watch?v=37mhB09h6E4&t=305s) datasette-otel-file-exporter*

You can configure it to store to an S3 bucket in Parquet file format. This makes it very cheap. So if you just do the occasional checks to see how slow your services are, if you're investigating something from a specific time period, like last night between 9 p.m. and 10 p.m. UTC, or if you just want to do occasional checks to see how fast your services are, that's available to you as well.

![A README section on writing to an S3 bucket using the obstore extra and the url config option. The example exports AWS\_ACCESS\_KEY\_ID, AWS\_SECRET\_ACCESS\_KEY and AWS\_REGION with placeholder values, then runs Datasette with uvx and the settings plugins.datasette-otel-file-exporter.url s3://my-bucket/telemetry and plugins.datasette-otel-file-exporter.format parquet.](/static/videos/day-22-opentelemetry-traces/frame-330.jpg)
*[5:30](https://www.youtube.com/watch?v=37mhB09h6E4&t=330s) Writing Parquet files to an S3 bucket*

And of course, you can also use all the different OpenTelemetry ecosystems that are out there, built for Python or not. It is all through Datasette.

Honestly, the easiest way I use it is I just get a link to [Datasette's OpenTelemetry documentation](https://docs.datasette.io/en/latest/internals.html\#opentelemetry). I give that to my agent. I tell it to figure out OpenTelemetry for my specific database, for my server. It can figure out which plugins to use and more importantly how to read these traces and how to debug issues that are really slow. That's the best way that I found to use it. I'm sure you'll find a good way to use it as well.

Again, this is all open source, OpenTelemetry built into Datasette core as of 1.0 alpha 41, I believe. So go ahead and check it out and let us know how it goes.
