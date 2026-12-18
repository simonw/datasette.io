---
title: 'Search open data portals and import data into Datasette'
video_id: oFLKMW2BvLA
duration: "3:31"
---

I have two new [Datasette](https://datasette.io/) plugins to demonstrate today. [Datasette Import from URL](https://github.com/datasette/datasette-import-from-url) and [Datasette Open Data Search](https://github.com/datasette/datasette-open-data-search). These two plugins play together very nicely.

![Two GitHub README pages side by side. datasette-import-from-url: import CSV, TSV and JSON from a URL into a new or existing Datasette table, streaming the file on the server so large files don't have to fit in memory. datasette-open-data-search: search public Socrata catalogs and open a prefilled Import from URL dialog in Datasette.](/static/videos/day-18-search-open-data-portals/frame-003.jpg)
*[0:03](https://www.youtube.com/watch?v=oFLKMW2BvLA&t=3s) The two new plugins*

So here's a fresh instance of Datasette, and thanks to these plugins, I have a new option called Search open data. This is going to search [Socrata](https://en.wikipedia.org/wiki/Socrata) open data portals across multiple different cities around the United States.

![The Search open data page in Datasette, with buttons for San Francisco, New York City, Chicago, Seattle and Los Angeles. San Francisco is selected, the portal URL is https://data.sf.gov and it lists 672 datasets in San Francisco, starting with Registered Business Locations, each with an Import button.](/static/videos/day-18-search-open-data-portals/frame-020.jpg)
*[0:20](https://www.youtube.com/watch?v=oFLKMW2BvLA&t=20s) Search open data*

Let's start with San Francisco, and we can now search for different datasets. I can pull in my absolute favourite, the San Francisco Street Tree Inventory. Let's do that.

![A search for "trees" returns 15 datasets in San Francisco. The first is San Francisco Street Tree Inventory, with 144,733 rows and 27 columns, followed by Street Tree Removal Notifications. Each has an Import button.](/static/videos/day-18-search-open-data-portals/frame-030.jpg)
*[0:30](https://www.youtube.com/watch?v=oFLKMW2BvLA&t=30s) Searching San Francisco for trees*

This has now taken us into the other new plugin, Import from URL. Import from URL lets you put in the URL to a CSV or TSV or JSON file and click Preview to fetch back those first rows and see what that's going to look like.

This looks pretty good. Let's set the primary key to that `treeid` column. And we're going to get a bit of metadata in here as well. We'll just call it `sf_trees`.

![The Import from URL dialog showing the first 20 rows of the CSV. The table name is sf\_trees and the primary key is treeid. Columns treeid, legalstatus, species and description can each be renamed and given a type, above sample rows such as Brisbane Box and Swamp Myrtle trees. Buttons: Cancel and Start import.](/static/videos/day-18-search-open-data-portals/frame-055.jpg)
*[0:55](https://www.youtube.com/watch?v=oFLKMW2BvLA&t=55s) Previewing the first rows before importing*

I click the Start Import button, and it's now loading 144,733 tree records in San Francisco. That'll take a few seconds. We can cancel and discard or stop it, but it worked.

![An import progress dialog for San Francisco Street Tree Inventory, CSV from data.sf.gov into sf\_trees. It says "Loaded 49,000 rows (144,733 expected)", 33%, with a View rows so far link and buttons for Cancel and discard, Stop and keep rows, and Close.](/static/videos/day-18-search-open-data-portals/frame-060.jpg)
*[1:00](https://www.youtube.com/watch?v=oFLKMW2BvLA&t=60s) The import in progress*

And now we can view that table. And because we have the [Datasette Charts](https://charts.datasette.io/) plugin, we can even get that all on a map. The map for San Francisco trees always looks a bit weird because some of them are incorrectly placed way out there in the Pacific.

![A chart of latitude and longitude for the sf\_trees table. The trees form a small dense cluster of blue dots in the middle of an otherwise empty map, zoomed far out to fit the misplaced ones.](/static/videos/day-18-search-open-data-portals/frame-077.jpg)
*[1:17](https://www.youtube.com/watch?v=oFLKMW2BvLA&t=77s) The trees on a map*

But that's pretty cool, right? We started with a search against a data portal, and within a few seconds we had 144,000 rows of trees all in our database.

Let's do another one of these, but we'll do it manually this time. I like birds, and Microsoft have a [Data Science for Beginners](https://github.com/microsoft/Data-Science-For-Beginners) class on GitHub with this rather nice CSV file of birds. So we're going to copy and paste the raw URL here. That's the URL to that raw data.

![GitHub showing data/birds.csv in the microsoft/Data-Science-For-Beginners repository, 444 lines. The columns include Name, ScientificName, Category, Order, Family, Genus and ConservationStatus, and the first rows are ducks, geese and swans.](/static/videos/day-18-search-open-data-portals/frame-100.jpg)
*[1:40](https://www.youtube.com/watch?v=oFLKMW2BvLA&t=100s) A CSV file of birds on GitHub*

And we're going to hit Database actions, Import from URL, stick in that, and we get a preview of those birds. In this case, there's no obvious primary key, so I'll just let it add one.

![The Import from URL dialog showing the first 20 rows of a 49.7 kB CSV file. The table name is birds and the primary key is set to "Add id (integer primary key)". The preview columns are Name, ScientificName, Category, Order and Family.](/static/videos/day-18-search-open-data-portals/frame-115.jpg)
*[1:55](https://www.youtube.com/watch?v=oFLKMW2BvLA&t=115s) Previewing the birds*

Click Start Import. 443 rows, and here is my database of birds. You'll notice that the data source is automatically recorded as the URL that we paste in. When we were working with the open data portals, we got the URL to the actual page of information about that data.

![The birds table in Datasette with 443 rows. Under the title it says Data source, followed by a link to the birds.csv URL on GitHub.](/static/videos/day-18-search-open-data-portals/frame-125.jpg)
*[2:05](https://www.youtube.com/watch?v=oFLKMW2BvLA&t=125s) The `birds` table, with its data source recorded*

We'll try one more. Database actions, Search open data. Let's pull in some Seattle parking data. We've got park addresses, parking ordinance violations, paid parking transactions. This sounds quite exciting. We're going to pull this one in.

![Search results from the Seattle portal. They include 72hr Parking Ordinance Violations with 527,338 rows, Paid Parking Transaction Data with 161,865 rows and 12 columns, and 2019 Paid Parking Occupancy, each with an Import button.](/static/videos/day-18-search-open-data-portals/frame-145.jpg)
*[2:25](https://www.youtube.com/watch?v=oFLKMW2BvLA&t=145s) Seattle parking datasets*

It's CSV format again. And this time, again, the Transaction ID looks to me like the correct primary key to use here. Hit Start Import. It's going to pull in 161,000.

And you'll note that we can click View rows so far to see what it's doing. It actually imports into a temporary table until it's got all of that data in, and then it renames that table once the import has finished.

![A Datasette table page for a table called \_import\_57c42d1408d5405288b366e5cbb2d916, with a padlock icon next to its name and more than 10,000 rows. The columns include Transaction ID, Meter Code, Transaction DateTime, Payment Mean and Amount Paid.](/static/videos/day-18-search-open-data-portals/frame-165.jpg)
*[2:45](https://www.youtube.com/watch?v=oFLKMW2BvLA&t=165s) The temporary table used during the import*

And here it is, paid parking transaction data. And once again, this one has latitudes and longitudes on it. So actually, what I'm going to do is I'm going to restart Datasette here. I'm going to add `--with datasette-maplibre`.

![A terminal showing the command uv run --no-project --with datasette-maplibre --with-editable ~/dev/ecosystem/datasette-import-from-url --with-editable ~/dev/ecosystem/datasette-open-data-search --with datasette-charts datasette serve --create data.db --internal internal.db --root --reload --secret 1 -p 8443.](/static/videos/day-18-search-open-data-portals/frame-185.jpg)
*[3:05](https://www.youtube.com/watch?v=oFLKMW2BvLA&t=185s) Restarting Datasette with `datasette-maplibre`*

Now, if I hit refresh on this page again, this time I've got a map of all of these in the city of Seattle.

![A map of Seattle above the paid\_parking\_transaction\_data table, with numbered blue clusters of parking transactions over the downtown area, the largest being 210, 131 and 111.](/static/videos/day-18-search-open-data-portals/frame-190.jpg)
*[3:10](https://www.youtube.com/watch?v=oFLKMW2BvLA&t=190s) Parking transactions on a map of Seattle*

So as you can see, this pairing of plugins lets us go from a little bit of curiosity around the world to imported data that we're now visualising on maps in just a few clicks.

These plugins are fresh off the press. I just got them working this morning. If you want to try them out, there'll be a link in the video description to [a Datasette Lite instance](https://lite.datasette.io/?install=datasette-open-data-search&root=1&data=1\#/-/open-data) that loads them up and lets you start exploring data.
