---
title: 'Large CSV imports in Datasette'
video_id: _M0VqicJWqA
duration: "3:42"
---

I'm Simon Willison and this is the first in a series of Advent Calendar videos I'll be making about features in my open source software [Datasette](https://datasette.io/).

I've got a brand new feature which I just released just about an hour ago, CSV and TSV import, so I figured that would be a good starting point.

![The Datasette changelog entry for 1.0a46, dated 2026-12-01, headed CSV and TSV imports of any size.](/static/videos/day-1-csv-imports/frame-015.jpg)
*[0:15](https://www.youtube.com/watch?v=_M0VqicJWqA&t=15s) The 1.0a46 changelog: CSV and TSV imports of any size*

Now, first up we're going to install Datasette. I can do that by typing `uv tool install datasette`. We want the latest alpha, so I'll add `--pre`. `datasette --version` confirms that this is indeed version 1.0a46.

![A terminal showing the end of the uv tool install output, then datasette --version reporting datasette, version 1.0a46, and the start of the next command being typed.](/static/videos/day-1-csv-imports/frame-035.jpg)
*[0:35](https://www.youtube.com/watch?v=_M0VqicJWqA&t=35s) `datasette --version` reports 1.0a46*

And I'm going to create a new database called pelicans. I'm going to run that with the `--root` option. And then I can click this link, and now I am signed into Datasette and I can start work.

But we need some data. I like pelicans. If you search my blog for pelicans, you can see that I've got... let's do pelican singular. I've got 74 sightings on my blog of pelicans. Here they are. And these are times when I went out in the wild and I saw a pelican.

![Search results on Simon Willison's Weblog for pelican, filtered to sightings: 74 results, the first listing Glaucous-winged Gull, Brown Pelican and Snowy Egret with bird photos.](/static/videos/day-1-csv-imports/frame-060.jpg)
*[1:00](https://www.youtube.com/watch?v=_M0VqicJWqA&t=60s) 74 pelican sightings on my blog*

And these, my pelican photos, I upload to [iNaturalist](https://www.inaturalist.org/). So this is an open data crowdsourcing website for animal sightings.

![An iNaturalist observation page for a California Brown Pelican, with a photo of the bird on the water and a map of observations.](/static/videos/day-1-csv-imports/frame-070.jpg)
*[1:10](https://www.youtube.com/watch?v=_M0VqicJWqA&t=70s) One of my pelican observations on iNaturalist*

iNaturalist, it turns out, have an export option. You can export vast amounts of their data as CSV. Here I'm saying I want to export all of their brown pelican sightings that were seen in 2026. I clicked this earlier, I downloaded the file, and I will show you what I can do with it.

![The iNaturalist Export Observations page, with a query for taxon Brown Pelican and year 2026.](/static/videos/day-1-csv-imports/frame-075.jpg)
*[1:15](https://www.youtube.com/watch?v=_M0VqicJWqA&t=75s) The iNaturalist export form, set to Brown Pelican observations from 2026*

So I'm going to go to the pelicans database, I'm going to click Create table, Create table from data, and I'm going to open up that observation file. And it previews it and shows me what those columns are going to look like. I can set a primary key.

![The Create a table in pelicans dialog: Previewing the first 100 rows of this 13.1 MB file. Column types are detected from the first 1,000 rows. A primary key menu is set to id above a preview of the columns.](/static/videos/day-1-csv-imports/frame-102.jpg)
*[1:42](https://www.youtube.com/watch?v=_M0VqicJWqA&t=102s) Previewing the 13.1 MB CSV file and choosing a primary key*

I'm going to click this button and just like that it has imported 26,000 CSV rows into this table.

![The dialog during the import, with a progress bar and the text 18,237 rows imported, 76% of 13.1 MB, plus a Stop import button.](/static/videos/day-1-csv-imports/frame-104.jpg)
*[1:44](https://www.youtube.com/watch?v=_M0VqicJWqA&t=104s) The import in progress*

![The new table page, observations825004, showing 26,113 rows and a list of suggested facets.](/static/videos/day-1-csv-imports/frame-107.jpg)
*[1:47](https://www.youtube.com/watch?v=_M0VqicJWqA&t=107s) 26,113 rows imported*

So, it's a table of data. What are some things we can do with it? I always start with data like this using a feature called faceting, where I can take any column here and I can say facet by this and see a count of rows. So here I'm seeing which users on iNaturalist saw the most pelicans in 2026.

I'm also going to add on the common name facet, because there are a few different types of pelicans who are categorized as brown pelicans. My favorite is the California brown pelican. There's also a Galápagos brown pelican.

![Two facets side by side. user\_login lists the users with the most observations, led by one with 247. common\_name lists Brown Pelican 23,358, California Brown Pelican 1,583, Galápagos Brown Pelican 756 and three more.](/static/videos/day-1-csv-imports/frame-145.jpg)
*[2:25](https://www.youtube.com/watch?v=_M0VqicJWqA&t=145s) Facets by `user_login` and `common_name`*

Let's take a look at this. So now we're seeing all of the sightings in 2026 where they saw a Galápagos brown pelican. We're also seeing who saw the most of these. So this user here saw 87 Galápagos brown pelicans in that year.

![The table filtered to common\_name Galápagos Brown Pelican, 756 rows. The user\_login facet now shows the top observer with 87.](/static/videos/day-1-csv-imports/frame-160.jpg)
*[2:40](https://www.youtube.com/watch?v=_M0VqicJWqA&t=160s) Filtered to Galápagos Brown Pelican, with the top observer on 87*

I'm going to drill down on them. Now I'm seeing just their sightings of that type of pelican.

We can also rearrange this table. If I click Choose columns, I can say, you know what, let's just have the user's login and when they saw it and the URL, the image URL, and we'll also have, let's do `place_guess`, and the common name.

![The Choose columns dialog, a list of column names with checkboxes and drag handles, showing 2 of 39 selected.](/static/videos/day-1-csv-imports/frame-175.jpg)
*[2:55](https://www.youtube.com/watch?v=_M0VqicJWqA&t=175s) The Choose columns dialog*

So if I do that, it trims down the table. And now I'm just seeing those columns that I requested.

![The table showing only the chosen columns: id, user\_login, created\_at and url, with each url linking to an iNaturalist observation.](/static/videos/day-1-csv-imports/frame-190.jpg)
*[3:10](https://www.youtube.com/watch?v=_M0VqicJWqA&t=190s) The table trimmed to the chosen columns*

So right away I can see that on the 24th of June, here is an iNat observation of a brown pelican by this person.

![An iNaturalist observation of a Galápagos Brown Pelican: a photo of a bird on the water in front of mangroves, with a map alongside.](/static/videos/day-1-csv-imports/frame-195.jpg)
*[3:15](https://www.youtube.com/watch?v=_M0VqicJWqA&t=195s) Following one of the links to the observation on iNaturalist*

As you can see, just from getting the CSV file into this software, we've already got a bunch of ways to start slicing and dicing it and beginning to understand things about it. And this is just the sort of most basic path that I take to analyzing data in Datasette.

Come back for more of this series and I'll show you all sorts of other tricks using Datasette plugins and other features of the software to really help tell stories through the data that you're exploring.
