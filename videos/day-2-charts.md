---
title: 'Datasette Charts'
video_id: gRBVV3mzfgA
duration: "5:21"
---

Today I'm going to demonstrate [Datasette Charts](https://charts.datasette.io/), a brand new plugin for Datasette that lets you draw charts against data and suggests useful charts for you.

![The Datasette Charts website: a Datasette plugin that suggests charts for any table, view or SQL query, and lets you build your own. Below is a screenshot of a row of suggested charts and a calendar heatmap.](/static/videos/day-2-charts/frame-002.jpg)
*[0:02](https://www.youtube.com/watch?v=gRBVV3mzfgA&t=2s) The Datasette Charts website*

We're going to start with the pelicans database that I created yesterday. I'm going to run `datasette pelicans.db` and click this link, and here we are in Datasette. So here's our pelicans data as before.

But we want to install a plugin. So I'm going to switch back to here and I'm going to type `datasette install datasette-charts`. That will pull in that charts plugin.

![A terminal over the Datasette table page. The install finishes with Successfully installed datasette-charts-0.5a0, then datasette pelicans.db starts the server on http://127.0.0.1:8001.](/static/videos/day-2-charts/frame-035.jpg)
*[0:35](https://www.youtube.com/watch?v=gRBVV3mzfgA&t=35s) Installing the plugin and restarting Datasette*

Now when I run `datasette pelicans.db` again we get this new suggested charts widget at the top of the page that suggests some charts. What this does is it looks at all of the data, and in fact it samples the data to try and get a feeling for it, and then suggests charts based on the column patterns.

![The observations table with a new Suggested charts row above the filters. Seven thumbnails: Map of latitude and longitude, Rows per week of observed\_on, Rows by license, Rows per week of time\_observed\_at, Rows per week of created\_at, Rows by num\_identification\_agreements and Distribution of positional\_accuracy. A note says suggestions are based on a sample of 8,705 of 26,113 rows.](/static/videos/day-2-charts/frame-046.jpg)
*[0:46](https://www.youtube.com/watch?v=gRBVV3mzfgA&t=46s) Suggested charts at the top of the table page*

So unsurprisingly for observations of pelicans (how many have we got? We've got 26,000) it thinks we should have a map. Here is a map of all of our pelican observations, and this is not a huge surprise. It turns out pelicans are coastal birds. They hang around on the west coast, on the other side in Florida, and there's this little cluster here that's the Galápagos Islands.

![A map of the Americas with blue squares along the Pacific coast from California to Central America, around the Gulf of Mexico, Florida and the Caribbean, and a small separate cluster in the Pacific at the Galápagos Islands.](/static/videos/day-2-charts/frame-060.jpg)
*[1:00](https://www.youtube.com/watch?v=gRBVV3mzfgA&t=60s) Every pelican observation on a map*

Let's do the faceting trick. I'm going to facet by common name, and we can see that we've got Brown Pelicans, California and Galápagos Brown Pelicans. It'll zoom the map in, and sure enough there's our cluster of pelicans around the Galápagos, and one little lone Galápagos pelican who popped off out of that.

![The map zoomed in after filtering to common\_name = Galápagos Brown Pelican: a cluster of points on the Galápagos Islands, with the coast of South America to the right.](/static/videos/day-2-charts/frame-082.jpg)
*[1:22](https://www.youtube.com/watch?v=gRBVV3mzfgA&t=82s) Filtered to the Galápagos Brown Pelican*

So maps are an obviously useful thing you can do. But let's see what other kinds of charts we have. I'm going to reset this back to all of the birds.

Let's look at the rows per week of `observed_on`. So `observed_on` is the date on which each of these observations were made. It detects the buckets, so it says per week is interesting. Let's change it to per day. When we do that we see something really interesting going on: there's a big spike here. What's going on there?

![A line chart titled Rows per day of observed\_on, running from January to December 2026. Most days are between 50 and 150 rows, with one sharp spike in late April. A tooltip on the spike reads 24 Apr 2026, 244.](/static/videos/day-2-charts/frame-115.jpg)
*[1:55](https://www.youtube.com/watch?v=gRBVV3mzfgA&t=115s) Rows per day, with a spike in late April*

And it turns out that was the City Nature Challenge 2026. Those were the dates when iNaturalist encourages people to go out and spot animals, and clearly a lot of people spotted pelicans.

That's actually a nice opportunity to show the annotations feature. This is a feature where you can add notes to the chart. I'm going to say I want a shaded range of `observed_on`, and I want it from 2026-04-24 to 2026-04-27, with the label "City Nature Challenge 2026". And that's essentially moved the chart down a bit to make space for that.

![The Add an annotation dialog. Kind is Shaded range of observed\_on values, from 2026-04-24 to 2026-04-27, with the label City Nature Challenge 2026. A preview of the chart shows the label above the shaded spike.](/static/videos/day-2-charts/frame-160.jpg)
*[2:40](https://www.youtube.com/watch?v=gRBVV3mzfgA&t=160s) Adding a shaded range annotation*

I'll click add, and now that's there permanently on that page. All of these annotations are saved in the URL. So if I was to share that or bookmark that or send it to somebody else, they would see this same annotated chart that we're looking at here.

![The line chart with the spike shaded and labelled City Nature Challenge 2026. The Annotations panel lists: Shaded observed\_on 2026-04-24 to 2026-04-27, City Nature Challenge 2026, with Edit and Remove buttons.](/static/videos/day-2-charts/frame-175.jpg)
*[2:55](https://www.youtube.com/watch?v=gRBVV3mzfgA&t=175s) The annotated chart*

OK, so that's pretty cool. We can do charts based on dates. We can also do things like bar charts. This is the license attached to the photographs. We can see that Creative Commons Attribution-NonCommercial is by far the most common license for most photos. That's kind of neat to see.

![A horizontal bar chart titled Rows by license. CC-BY-NC is by far the longest bar at 18.2K, followed by empty at 4,446 and CC-BY at 1,935, then five much smaller bars.](/static/videos/day-2-charts/frame-186.jpg)
*[3:06](https://www.youtube.com/watch?v=gRBVV3mzfgA&t=186s) Rows by license as a bar chart*

But let's try something a little bit more sophisticated. One of the charts that Datasette Charts supports is the box plot, and a box plot gives you statistics around things. It's not very interesting here, but what's interesting is if we say, you know what, I want to see for the common name of the pelicans, so for the different kinds of pelican, show me the latitude at which they have been observed. Here's our latitude. And I'm going to say, yep, show me the median latitude.

And this right now is showing us something really interesting. Galápagos Brown Pelicans have a very tight range of latitudes. They're all basically here, around in the same place. And the California Brown Pelican has a much wider range. It's mostly around here, but it has been seen all the way out here and all the way out there. This is a really good way of visualizing how densely populated or spread apart the values are.

![A box plot titled Distribution of latitude by common\_name, with one row each for California Brown Pelican, Brown Pelican, Eastern Brown Pelican, West Indian Brown Pelican, Tropical Pacific Brown Pelican and Galápagos Brown Pelican. A tooltip on the California row shows a median of 36.61 and quartiles of 33.72 and 37.74.](/static/videos/day-2-charts/frame-240.jpg)
*[4:00](https://www.youtube.com/watch?v=gRBVV3mzfgA&t=240s) Box plot of latitude for each kind of pelican*

The Brown Pelican here is actually the sort of parent category of all of these, so unsurprisingly that has the largest range attached to it.

I'll show you one more chart, because it's one that I really like, and that is the calendar chart. So again we're looking at rows per day of `observed_on`, and you can see this right here is that little dense patch that's that City Nature Challenge. There's also, interestingly, July the 4th is a popular day to go out and look at pelicans.

![A calendar heatmap titled Rows per day of observed\_on, one cell per day of 2026, with a few much darker cells in late April. A tooltip reads Friday 24 Apr 2026, Rows 244.](/static/videos/day-2-charts/frame-270.jpg)
*[4:30](https://www.youtube.com/watch?v=gRBVV3mzfgA&t=270s) The calendar heatmap*

And once again we can filter this down. So if we want to look at just the Galápagos Brown Pelican, we can see that there are whole days where nobody reported these, because they're a lot less common. There aren't always iNaturalist users out there in the Galápagos making observations.

But yeah, so this is Datasette Charts. As you can see there's a whole bunch of different chart types. We also have histograms and scatter plots and all of these different things going on.

![A histogram of num\_identification\_agreements with the Chart type menu open, listing Histogram, Bar chart, Line chart, Scatter plot, Map, Stacked bar chart, Calendar heatmap, Box plot and Active over time.](/static/videos/day-2-charts/frame-300.jpg)
*[5:00](https://www.youtube.com/watch?v=gRBVV3mzfgA&t=300s) A histogram, with the full list of chart types*

But the really magical thing about this, I think, is the way it evaluates all of your data and the sort of patterns within your data, and often makes a very good guess at the kind of chart that might be useful.

You can also extend Datasette Charts with additional plugins, so I'll demonstrate those in a future video.
