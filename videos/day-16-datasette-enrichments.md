---
title: 'Datasette Enrichments'
video_id: WpLscCvXOCg
duration: "3:46"
---

Let's talk about [Datasette Enrichments](https://enrichments.datasette.io/), a system for [Datasette](https://datasette.io/) that lets you enrich your data. So you start with data in a table, and you can do things like geocode addresses or look things up against other tables or all sorts of other useful transformations.

![The Datasette Enrichments documentation. It says an enrichment is a bulk operation that can be applied to a set of rows from a table, executing code for each of those rows. Potential uses include geocoding an address, extracting parts of a product code using regular expressions, fetching data from a URL and executing OCR against a linked image or PDF file.](/static/videos/day-16-datasette-enrichments/frame-005.jpg)
*[0:05](https://www.youtube.com/watch?v=WpLscCvXOCg&t=5s) The Datasette Enrichments documentation*

I've got a database here. This is an orders table, and it's got various different columns. And in this particular database I've got orders, and I've also got countries. So what I'm going to do is I'm going to use a default enrichment to turn that country value here into a reference to the existing table.

![The orders table in Datasette, showing 420 rows with id, customer, country, price, qty and payload columns. The first rows have the countries United States, United Kingdom and Japan.](/static/videos/day-16-datasette-enrichments/frame-030.jpg)
*[0:30](https://www.youtube.com/watch?v=WpLscCvXOCg&t=30s) The `orders` table, with country names stored as text*

So I can hit Table actions, Enrich selected data. These are the currently available enrichments from plugins I've got.

![The Enrich data dialog for the orders table, with 420 rows selected and three enrichments to pick from. Regular expressions: run search-and-replace or extract data into new columns. OpenCage geocoder: geocode to latitude/longitude points. Resolve foreign keys: match values against another table and fill in missing foreign keys.](/static/videos/day-16-datasette-enrichments/frame-035.jpg)
*[0:35](https://www.youtube.com/watch?v=WpLscCvXOCg&t=35s) Selecting an enrichment*

So I'll do Resolve foreign keys, and let's say we want to resolve the country column against that countries table, matching on the name column. And we'll put in a `country_id` foreign key. It gives me this little preview here showing me what's going to happen, which looks realistic to me, so let's enrich data and let that roll.

![The Resolve foreign keys form with country\_id as the foreign key column. A preview of the first 100 matching rows says it will add country\_id referencing countries.id, with 100 matched: United States 1, United Kingdom 2, Japan 3, Canada 4, Brazil 5.](/static/videos/day-16-datasette-enrichments/frame-050.jpg)
*[0:50](https://www.youtube.com/watch?v=WpLscCvXOCg&t=50s) Previewing the new `country_id` column*

You can see it did 420 rows. That's the whole table, but it did get two errors.

![The orders table with a panel for Resolve foreign keys, Job #1. The progress bar is full and it reads Finished, 420 of 420 rows processed, 2 errors, 100%.](/static/videos/day-16-datasette-enrichments/frame-060.jpg)
*[1:00](https://www.youtube.com/watch?v=WpLscCvXOCg&t=60s) The finished job, with two errors*

We'll click on Errors, and we can see there were no matching rows in `countries.name` for rows 415 and 419.

![The \_enrichment\_errors table filtered to job\_id = 1. It has a single row, with row\_pks of \[415, 419\] and the error "No matching row in countries.name".](/static/videos/day-16-datasette-enrichments/frame-065.jpg)
*[1:05](https://www.youtube.com/watch?v=WpLscCvXOCg&t=65s) The `_enrichment_errors` table*

I should make that a better UI, but for the moment let's say where ID is in those two here. And we can see that "Untied States" and "Austrlia" are misspelt, and that's why it couldn't match them.

![The orders table filtered to two rows. Row 415 has the country Untied States and row 419 has the country Austrlia.](/static/videos/day-16-datasette-enrichments/frame-080.jpg)
*[1:20](https://www.youtube.com/watch?v=WpLscCvXOCg&t=80s) The two rows that didn't match*

But for the ones that it did match, it added a new column. There's now a `country_id` column over here. Let's move that here. And those are foreign keys through, and if we click through to South Korea we'll see all of the orders.

![The orders table with the new country\_id column moved next to the original country column. Each value is a linked country label followed by its numeric ID, such as Japan 3, Canada 4 and Brazil 5. The mouse pointer is over South Korea, 16.](/static/videos/day-16-datasette-enrichments/frame-091.jpg)
*[1:31](https://www.youtube.com/watch?v=WpLscCvXOCg&t=91s) `country_id` values link to the countries table*

So that worked pretty well. That was a nice sort of starting point. Let's take a look at another enrichment. So we've got books, and books have this SKU column. And what if we wanted to split that into the first part and the last part?

![The books table with sku, title, author, genre, series, format and price columns. The SKUs are three letters, a hyphen and three digits, such as TID-001 for The Lighthouse Keeper's Ledger and LAN-001 for The Tram at Midnight.](/static/videos/day-16-datasette-enrichments/frame-105.jpg)
*[1:45](https://www.youtube.com/watch?v=WpLscCvXOCg&t=105s) The `books` table and its `sku` column*

So we can do that using the [Regular expressions](https://datasette.io/plugins/datasette-enrichments-re2) enrichment. But if we're going to do that, we have to type in the syntax for a regular expression. I don't feel like doing that.

So the other feature of Datasette Enrichments is it integrates with [Datasette Agent](https://agent.datasette.io/). I'm going to say "Tell me about the SKU column in books." Okay, and it's telling me about that. I'm going to say "Now run an enrichment to split that into separate columns".

The Enrichments plugin adds this documentation tool, which it can use to learn about enrichments, and it provides a mechanism for opening a form and pre-filling it.

![A Datasette Agent chat. The agent has explained that all 36 books have a unique SKU, exactly 7 characters long, with six 3-letter prefixes. After the prompt "Now run an enrichment to split that into separate columns" it has called two tools, enrichment\_docs and enrichment\_options.](/static/videos/day-16-datasette-enrichments/frame-134.jpg)
*[2:14](https://www.youtube.com/watch?v=WpLscCvXOCg&t=134s) The agent consults the enrichment tools*

So here it has built us that regular expression. And I can click Enrich data and it'll run through.

![The chat on the left and the Enrich data form for the books table on the right. The capture mode is "Use named capture groups and store in multiple columns" and the regular expression captures sku\_prefix as three capital letters and sku\_number as three digits. The agent's message says to review the form and click Enrich data to start the job.](/static/videos/day-16-datasette-enrichments/frame-145.jpg)
*[2:25](https://www.youtube.com/watch?v=WpLscCvXOCg&t=145s) The form, pre-filled with a regular expression*

And now we have two new columns. We have the `sku_number` and the `sku_prefix`. So here Datasette Agent set up that enrichment for us. We still got to click and run it, but it wrote the regular expression, which is pretty convenient.

![The books table beside the chat, scrolled right to the new columns. sku\_prefix is TID on every visible row and sku\_number runs from 001 to 006.](/static/videos/day-16-datasette-enrichments/frame-160.jpg)
*[2:40](https://www.youtube.com/watch?v=WpLscCvXOCg&t=160s) The new `sku_prefix` and `sku_number` columns*

I'll demonstrate one more enrichment because it's my personal favourite. We've got a list of places here with a whole bunch of addresses. And for this one, I'm going to Enrich selected data and I'm going to select [OpenCage geocoder](https://datasette.io/plugins/datasette-enrichments-opencage). I'm going to give it the address as an input, and here I need an API key.

![The Enrich data form for the places table. The geocode input is a template that uses the address column. Below it are an optional field for a column to store the full JSON in and an empty field for an OpenCage API key.](/static/videos/day-16-datasette-enrichments/frame-175.jpg)
*[2:55](https://www.youtube.com/watch?v=WpLscCvXOCg&t=175s) Configuring the OpenCage geocoder*

I could have saved one earlier. In this case I need to go and get one to paste in. So I'll paste in my API key. I hit Enrich data. This one's running a bit slower, which means that we actually get to see the progress bar moving in real time. And if I hit refresh on this page, we can see that it has filled in the latitude and longitude columns.

![The places table with addresses from around the world and latitude and longitude columns. Rows up to 15, in New Delhi, have coordinates. The rows after that, in Cape Town and Portland, are still blank.](/static/videos/day-16-datasette-enrichments/frame-192.jpg)
*[3:12](https://www.youtube.com/watch?v=WpLscCvXOCg&t=192s) Latitude and longitude, filled in as the job runs*

Because we have the [Datasette MapLibre](https://github.com/datasette/datasette-maplibre) plugin installed, we even get an automatic map of all of these places that have been geocoded for us.

![A world map above the places table, with points in North and South America, Europe, Asia and Australia. Clusters labelled 2 and 3 mark the eastern United States and western Europe. There are controls for the view, the colour, Filter to this area and Download GeoJSON.](/static/videos/day-16-datasette-enrichments/frame-195.jpg)
*[3:15](https://www.youtube.com/watch?v=WpLscCvXOCg&t=195s) An automatic map of the geocoded places*

There's full job management here. I can cancel a job while it's running. I can pause jobs. I can see an archive of all of the jobs that I've run if I go to the Enrichment jobs page.

![A dialog for Enrichment job #3 on the places table, OpenCage geocoder. It is running, with 30 of 50 rows processed, and has Pause job and Cancel job buttons. Below are the table, the start time and the configuration.](/static/videos/day-16-datasette-enrichments/frame-205.jpg)
*[3:25](https://www.youtube.com/watch?v=WpLscCvXOCg&t=205s) Managing a job while it runs*

And we're finished!

![The places table with the OpenCage geocoder job panel showing Finished, 50 of 50 rows processed, 100%. The map below it now has many more points.](/static/videos/day-16-datasette-enrichments/frame-218.jpg)
*[3:38](https://www.youtube.com/watch?v=WpLscCvXOCg&t=218s) All 50 places geocoded*

So that's Datasette Enrichments. As you can see, it's plugin-based. We can build new plugins to add all kinds of additional ways of enriching our data and benefit from this standard interface with the progress bar and the job management for applying these things to our different tables.
