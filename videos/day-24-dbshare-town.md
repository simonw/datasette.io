---
title: 'Sharing SQLite databases with others on dbshare.town'
video_id: Vv4sgzu250g
duration: "5:07"
---

*Today's video is presented by [Alex Garcia](https://alexgarcia.xyz/), the creator of dbshare.town.*

[dbshare.town](https://dbshare.town/) is a social network for sharing SQLite databases, and we're going to try it out.

![The dbshare.town homepage, headed "Publish SQLite databases to your PDS". "dbshare.town is a place to share databases you create or curate: city budgets, bird counts, side-project scrapers. Your databases live in your own ATProto account, under the handle you already use. Find what others have published, like the ones you love, and open any of them in the browser to start digging." Below are Explore, Your databases and Liked tabs.](/static/videos/day-24-dbshare-town/frame-005.jpg)
*[0:05](https://www.youtube.com/watch?v=Vv4sgzu250g&t=5s) The dbshare.town homepage*

This right here is dbshare.town, a simple little application, and people have already uploaded their own SQLite databases of weird niche datasets of whatever into the social network. It works very similarly to GitHub or [Kaggle Notebooks](https://www.kaggle.com/code) or any of those other services.

![A list of shared databases: Synthetic creek practice dataset and Creek study: reviewed anonymized extract from jonnydubowsky.bsky.social, nba-rosters from pooleparty.hoopnerd.xyz and 2018 Central Park Squirrel Census from simonwillison.net. Each shows a description, table names, file size, when it was updated and an "Open in" menu.](/static/videos/day-24-dbshare-town/frame-010.jpg)
*[0:10](https://www.youtube.com/watch?v=Vv4sgzu250g&t=10s) Databases people have shared*

You click on a dataset, you have a page for it. We have an integration with [Datasette Lite](https://lite.datasette.io/).

![The page for simonwillison.net / 2018 Central Park Squirrel Census: created 2 weeks ago, 616.0 KB, CC0 1.0 Universal, with 6 likes. It lists one table, 2018\_central\_park\_squirrel\_census, with 3,023 rows and its column names, next to an "Open in Datasette Lite" button.](/static/videos/day-24-dbshare-town/frame-025.jpg)
*[0:25](https://www.youtube.com/watch?v=Vv4sgzu250g&t=25s) The page for the [2018 Central Park Squirrel Census](https://dbshare.town/@simonwillison.net/3n46v7zz7ud2d)*

So again, these are SQLite databases. If you click this button, it will download the SQLite database and open it in WebAssembly in your browser inside of Datasette Lite. So you can look at the tables, look at rows, do filters, facets, all that other stuff, all in the browser.

![The 2018\_central\_park\_squirrel\_census table open in Datasette Lite, with 3,023 rows, a list of suggested facets and a Tail twitches facet showing counts for false and true.](/static/videos/day-24-dbshare-town/frame-047.jpg)
*[0:47](https://www.youtube.com/watch?v=Vv4sgzu250g&t=47s) Faceting by tail twitches in Datasette Lite*

That is the beauty of Datasette Lite. Even though [Datasette](https://datasette.io/) is a Python application, it still runs within your web browser.

One nice thing about dbshare.town is that I do not host these databases myself. It is my website, but the databases are actually stored within your [personal data server](https://atproto.com/guides/glossary\#pds-personal-data-server), or PDS, on the [AT Protocol](https://atproto.com/) network, the same protocol that backs [Bluesky](https://bsky.app/). And I'm going to prove it to you right now.

In dbshare.town, I'm going to upload a little SQLite database that I have, this `mugs.db`. It's a simple little database that contains all the coffee mugs that I own. I'm going to upload it directly like this, to the public but not in public listings, just because I want an unlisted database for this little demo.

![The New database form with the name set to mugs and empty Description and License fields. Under "Who can see this?" the options are Private (beta), "Only you, stored in a private space on your PDS", and Public, "Anyone can download it from your PDS". Public is selected. A checked "Include in public listings" box says "Show it in Explore and search. Either way it's public." Below are Publish and Cancel buttons.](/static/videos/day-24-dbshare-town/frame-080.jpg)
*[1:20](https://www.youtube.com/watch?v=Vv4sgzu250g&t=80s) Choosing who can see the new database*

And once I have this uploaded, here is, as we saw before, this database in dbshare.town. I can open it up in Datasette Lite, all that stuff.

![The "Your databases" tab with the message: Uploaded "mugs". Open in Datasette Lite. The mugs database is listed as unlisted, 8.0 KB, created just now.](/static/videos/day-24-dbshare-town/frame-084.jpg)
*[1:24](https://www.youtube.com/watch?v=Vv4sgzu250g&t=84s) The uploaded database*

But what I can also do is I can just download this blob directly. This blob, this SQLite file, is hosted on my personal data server, my PDS.

![The page for alexgarcia.xyz / mugs, marked unlisted, with its "Open in" menu showing three links: lite.datasette.io for Datasette Lite, pdsls.dev for the raw record, and Blob URL, which downloads the file.](/static/videos/day-24-dbshare-town/frame-097.jpg)
*[1:37](https://www.youtube.com/watch?v=Vv4sgzu250g&t=97s) The Blob URL downloads the file from the PDS*

This requires some knowledge of the AT Protocol and Bluesky. But essentially, whenever you upload a photo or video or send out a post on Bluesky, it gets stored in your PDS, a personal data server, a server that is most likely run by Bluesky themselves. Bluesky doesn't host everything in some giant server. They have one little server for every single user.

So when I upload this SQLite file, it gets uploaded to my PDS. And all dbshare.town is, it is simply a cached listing of all these public databases that are out there, which means I personally, as the operator of dbshare.town, don't have to moderate or handle these large database files. I'm not paying to host them. It's hosted on your PDS, which is eventually hosted by Bluesky. So it's much easier and cheaper for me to run.

But I still get all the social benefits that an AT Protocol website can have. So I can go to these datasets. I can like them. I could follow users.

![The page for jonnydubowsky.bsky.social / Synthetic creek practice dataset, with the mouse pointer by its Like button. It lists five tables: \_license, practice\_queries, sample\_runs, sensor\_readings and sites.](/static/videos/day-24-dbshare-town/frame-155.jpg)
*[2:35](https://www.youtube.com/watch?v=Vv4sgzu250g&t=155s) Datasets can be liked*

There's RSS feeds. It makes sharing databases a little bit more social.

![The profile page for @jonnydubowsky.bsky.social, with Databases and Likes tabs, two databases listed and an RSS feed icon in the top right.](/static/videos/day-24-dbshare-town/frame-158.jpg)
*[2:38](https://www.youtube.com/watch?v=Vv4sgzu250g&t=158s) A user's page, with an RSS feed*

Now, of course, there are other alternatives. If you wanted to just share a SQLite database with others, you can upload it as a [gist on GitHub](https://gist.github.com/). Hugging Face has its own weird little [datasets feature](https://huggingface.co/datasets), although it's typically for machine learning and AI data.

![The Hugging Face Datasets page in dark mode, showing 1,199,901 datasets with filters for modalities, size, format and type.](/static/videos/day-24-dbshare-town/frame-173.jpg)
*[2:53](https://www.youtube.com/watch?v=Vv4sgzu250g&t=173s) Hugging Face Datasets*

There's also, of course, you can just upload it directly to an [S3 bucket](https://aws.amazon.com/s3/) of your choosing.

But I like dbshare.town for a few reasons. Like I said before, it is not a centralized service, so it does not require me running dbshare.town forever. This data is hosted on your PDS, so you can export it at any time. You can delete your own data. It is all owned by you. It's a decentralized service, one of the few benefits that come from the AT Protocol network.

This is also a little bit more social than other ways, which I really appreciate. I can follow users. I can see what people have. I have planned features for shared SQL queries that you can share with others and other teams, and other more social features to make this feel more like a plaza or community than anything else.

Additionally, the AT Protocol network has a lot of APIs, so you can follow people. You can listen to the [Jetstream](https://github.com/bluesky-social/jetstream) WebSocket for all databases that people share and back them up yourselves, or follow different accounts that have it.

One of the benefits of dbshare.town using SQLite files and using Datasette Lite as the main way to view data is that you can also take advantage of Datasette Lite's recent features, like adding new PyPI plugins. So in this case, in the URL, we have an `install=datasette-maplibre`. This installs a recent Datasette plugin by [Simon Willison](https://simonwillison.net/), [datasette-maplibre](https://github.com/datasette/datasette-maplibre), that adds [MapLibre](https://maplibre.org/) into Datasette so you can look at geographic data within Datasette.

So the same squirrel census that was shared on dbshare.town, that is hosted on Simon Willison's PDS, can be opened within Datasette Lite with additional Python PyPI packages. So that way we get a nice map of all the squirrels that have been found in Central Park in New York City, all in your web browser.

![The squirrel census table in Datasette Lite with a map of Manhattan above the rows. Numbered blue clusters fill Central Park, a note reads "All 3,023 rows are on the map", and a Primary Fur Color facet lists Gray 2,473, Cinnamon 392 and Black 103.](/static/videos/day-24-dbshare-town/frame-266.jpg)
*[4:26](https://www.youtube.com/watch?v=Vv4sgzu250g&t=266s) Squirrels in Central Park, mapped by datasette-maplibre*

One last feature of dbshare.town is that there's also private databases. The AT Protocol has a recent concept called [Spaces](https://atproto.com/guides/spaces), where you can have permissioned data. So you do have a vault in dbshare.town for databases that only you can access.

![The "Your databases" tab filtered to Private, showing one database called tmp with a padlock and a private label.](/static/videos/day-24-dbshare-town/frame-280.jpg)
*[4:40](https://www.youtube.com/watch?v=Vv4sgzu250g&t=280s) Private databases*

This is a database that I uploaded a while back. It's completely private to me. Sharing this private link won't work with anyone unless you're logged in as me.

![The page for alexgarcia.xyz / tmp, marked private, with Edit, Delete and Download options. It says "Stored in a private space on your PDS, not in your public repo. Your PDS host can still read it, since it isn't encrypted."](/static/videos/day-24-dbshare-town/frame-300.jpg)
*[5:00](https://www.youtube.com/watch?v=Vv4sgzu250g&t=300s) A private database*

So again, this is dbshare.town. If you have any fun ideas or any weird niche datasets that are available, feel free to upload them there, share with other people and let us know how it goes.
