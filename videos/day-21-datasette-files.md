---
title: 'Datasette Files'
video_id: m_CXDoCtn1Q
duration: "4:33"
---

[Datasette Files](https://github.com/datasette/datasette-files) is a plugin that adds file handling to [Datasette](https://datasette.io/). Let's jump straight in with a demo.

Here is a Datasette instance running this Datasette Files plugin. So now I can click "Manage files".

![A Datasette instance with a demo database and no tables yet. The menu in the top right shows "Signed in as root" with items Jump to..., Create API token, Manage files and Log out.](/static/videos/day-21-datasette-files/frame-010.jpg)
*[0:10](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=10s) The "Manage files" menu item*

I get my own little private file storage area where I can start uploading files into Datasette.

![The Files page. A sidebar lists All files and My Files (0) with a New folder button. The main area has an "Upload to" menu set to My Files, a "Drag and drop files here, or browse" area and the text "No files yet."](/static/videos/day-21-datasette-files/frame-012.jpg)
*[0:12](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=12s) The Files page*

Let's start by dragging in a CSV file, unsurprisingly, with a bunch of pelican data in it. So I can upload this.

![The Files page now lists 1 file: Brown Pelican\_Virginia\_locations\_Lamb and Jodice.csv in the My Files folder, type text/csv, 1307372 bytes, with a Select all checkbox and a Create rows... button above it.](/static/videos/day-21-datasette-files/frame-028.jpg)
*[0:28](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=28s) A CSV file uploaded*

And now, normally when we work with CSVs in Datasette, we add them to tables. Here we've got the original file stored by Datasette, in this case in the file system, but it can also store them in S3. Or by default, it can store them in BLOB columns in tables within Datasette itself.

But we've got this file now, and we can download it again, or we can import that into a table.

![The page for Brown Pelican\_Virginia\_locations\_Lamb and Jodice.csv, with a File actions button and details: a File ID starting df-, Content Type text/csv, Size 1307372 bytes, Storage disk (filesystem), a sha256 Content Hash, Uploaded By root, a "Files in this upload" link and a download link.](/static/videos/day-21-datasette-files/frame-046.jpg)
*[0:46](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=46s) The page for that file*

So we can say, yeah, let's import that and create a new table from it.

![An "Import Brown Pelican\_Virginia\_locations\_Lamb and Jodice.csv" page with a Table name field, an Import button and a preview of the rows: individual-local-identifier, timestamp, location longitude, location latitude, tag id, phenological season and stages columns.](/static/videos/day-21-datasette-files/frame-050.jpg)
*[0:50](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=50s) Importing the CSV into a table*

What's useful about this is it means that if we've stored the original data in files, we can recreate it in the future and potentially record transformations we've made to it and give ourselves a sort of undo step going all the way back to that original data.

![A full green progress bar under "Importing Brown Pelican\_Virginia\_locations\_Lamb and Jodice.csv", with the message "Import complete! View table" and "24071 rows imported".](/static/videos/day-21-datasette-files/frame-055.jpg)
*[0:55](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=55s) Import complete*

So that's a table. That's fine. We've been able to do this for quite a while using other methods.

Let's do something more fun with some images. Here's some wildlife photography I've done recently. Let's grab all of these.

![The macOS Photos app showing a grid of bird and wildlife photographs, including ospreys, a sea otter, pelicans, a heron and a dark bird perched on a wire.](/static/videos/day-21-datasette-files/frame-075.jpg)
*[1:15](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=75s) Wildlife photos*

I'm going to drag these and drop them into this area here. Oh, actually, we got a movie file there that I didn't mean to grab. But here we go, we've got a bunch of files staged and ready to upload.

![A list of staged files below the drop area, each with a thumbnail, filename and size - CC5A0554.JPG 1.1 MB, CC5A0570.JPG 3.0 MB, CC5A0577.JPG 3.7 MB and more - and an x to remove each one.](/static/videos/day-21-datasette-files/frame-083.jpg)
*[1:23](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=83s) Files staged for upload*

Can hit "Upload all". And now these have been added into the Datasette file system as well, and it's generated little thumbnails too.

We could leave it at that. There's a feature here that allows us to create rows for those files.

![A "Files in this upload" page with 14 results, Select all ticked and "14 selected" next to a Create rows... button. Each row has a thumbnail, a filename such as CC5A0622.JPG, the My Files folder, type image/jpeg, a size in bytes and an upload time.](/static/videos/day-21-datasette-files/frame-097.jpg)
*[1:37](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=97s) The uploaded files, all selected*

We can insert them into an existing table, or we can create a new table. Let's create one called `wildlife_photos`.

![A Create rows dialog for 14 files. Database is demo, Table is "New table..." and the New table name is wildlife\_photos. "Each file becomes one row with an automatic integer primary key named id." Under Columns, File ID maps to a column called file and Original filename to filename, with "+ Add field..." and "Add constant" controls and a ticked "Skip duplicate files" option.](/static/videos/day-21-datasette-files/frame-107.jpg)
*[1:47](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=107s) Create rows*

By default, that'll put the file IDs in a file column, but we can add additional fields. Let's say, you know what, we're going to add the width and the height. This is all from the EXIF data on those photographs. Latitude and longitude, and I'm going to throw in my lens model as well.

![The Columns list now also maps Width (pixels) to width, Height (pixels) to height, Latitude to exif\_latitude and Longitude to exif\_longitude. The "+ Add field..." menu is open with File details options - Original filename, Size (bytes), Content type, SHA-256 content hash, Uploaded at, Uploaded by, Storage source, Upload batch, Search text - followed by an EXIF group. A warning behind it says people who can read this table may see GPS coordinates.](/static/videos/day-21-datasette-files/frame-122.jpg)
*[2:02](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=122s) Adding fields from the EXIF data*

Hit "Preview". Shows us it's going to do this. Looks like the latitude and longitude are going to be null for all of these because my camera doesn't capture that data.

![The preview step of the Create rows dialog: one row per photo with a thumbnail, file ID, filename, width and height such as 6960 and 4640, and NULL for both latitude and longitude. Buttons read Back, Cancel and "Create 14 rows".](/static/videos/day-21-datasette-files/frame-128.jpg)
*[2:08](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=128s) Previewing the rows*

But if I click "Create 14 rows", we now have a new table called `wildlife_photos` that has all of those photos in with that extracted metadata as well. I can see which lens I used, and I've got the widths and heights.

![The wildlife\_photos table with 14 rows and suggested facets for width and height. Columns are filename, width, height, exif\_latitude, exif\_longitude and exif\_lens\_model, which reads "RF200-800mm F6.3-9 IS USM" for each row.](/static/videos/day-21-datasette-files/frame-142.jpg)
*[2:22](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=142s) The wildlife\_photos table*

This is now data in Datasette which we can export as JSON. We can pull it out to CSV. We can run SQL queries against these files.

And if we want to add more photos here, we can do "Add files to this table". And we'll drag in this photograph I took with my phone. So this one should have EXIF data. This was of a dinosaur running a bodega up in Brooklyn.

![An Add files dialog for demo / wildlife\_photos: "Each file adds one row using the saved column mappings. Duplicate files are skipped." IMG\_8698.jpeg, 4.6 MB, is staged, with a "Choose existing files" link and Cancel and "Upload 1 file" buttons.](/static/videos/day-21-datasette-files/frame-160.jpg)
*[2:40](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=160s) Add files to this table*

And sure enough, we now get a map because one of our photographs has that latitude and longitude attached to it.

![A street map of Brooklyn above the table, with a marker and a popup showing the new row's width 5712, height 4284, a latitude and longitude, and a lens model beginning "iPhone 17 Pro Max back triple camera". Below the map: "1 of 15 rows have a location".](/static/videos/day-21-datasette-files/frame-170.jpg)
*[2:50](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=170s) A map appears*

So we've been able to build a very quick photo gallery here with a map as well, just using that Datasette Files plugin with the [Datasette MapLibre plugin](https://github.com/datasette/datasette-maplibre) for that map visualization.

And now I can do things like facet by lens model and see that 14 were taken with this RF200-800mm and one of them was taken with my iPhone 17.

![The exif\_lens\_model facet with two values: "RF200-800mm F6.3-9 IS USM" with a count of 14 and "iPhone 17 Pro Max back triple camera 6.765mm f/1.78" with a count of 1. The map sits below, with "Filter to this area" and "Download GeoJSON" buttons.](/static/videos/day-21-datasette-files/frame-187.jpg)
*[3:07](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=187s) Faceting by lens model*

By default, the files that you add to Datasette go into a private folder for you called My Files, but you can also create new folders for sharing with other people. I'm going to create a Photography folder,

![A New folder dialog with Photography typed into the Folder name field, and Cancel and Create folder buttons.](/static/videos/day-21-datasette-files/frame-203.jpg)
*[3:23](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=203s) Creating a new folder*

and then I can move photographs into that, or I can upload photos directly.

![A "Move to folder" dialog: "CC5A0622.JPG is in My Files". The Destination menu has Photography highlighted. A warning reads "People who can view files in the destination folder may gain access. People who rely on the current folder for access may lose it." Buttons read Cancel and Move file.](/static/videos/day-21-datasette-files/frame-207.jpg)
*[3:27](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=207s) Moving a file into the folder*

I'm going to add a bulk move operation as well for reassigning multiple photographs at once.

As is common with Datasette, Datasette Files implements [its own plugin hooks](https://github.com/datasette/datasette-files/blob/37b8563/docs/plugin-hooks.md) which allow other plugins to add things like actions you can take on files, metadata extractors. We've seen it extracting EXIF data. These plugins will be able to do things like extract the text from PDFs and to register alternative storage types.

![docs/plugin-hooks.md in the datasette-files repository on GitHub, showing the register\_files\_metadata\_extractors and register\_files\_storage\_types hooks. The second is described as a way "to register a custom storage backend, such as S3 or Google Cloud Storage", with a Python example that returns an S3Storage class.](/static/videos/day-21-datasette-files/frame-232.jpg)
*[3:52](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=232s) The plugin hooks documentation*

The default storage types are on your file system or in BLOB columns, but we also have plugins like [datasette-files-s3](https://github.com/datasette/datasette-files-s3) that can store your files in an S3 bucket.

I'm most excited about Datasette Files as a dependency for other plugins. [Datasette Agent](https://github.com/datasette/datasette-agent) doesn't support vision models at the moment. There's no way to attach photographs or images to your chats. Once it depends on Datasette Files, we'll have somewhere to store those, which means we'll be able to build out vision capabilities in that plugin too.

If you want to try this out, the GitHub repository is [datasette/datasette-files](https://github.com/datasette/datasette-files). And there's [a link to try this out in your browser](https://lite.datasette.io/?install=datasette/datasette-files@37b8563&root=1&data=1\#/-/files) in the description of this video.

![The datasette/datasette-files repository on GitHub, with the description "Upload files to Datasette", 157 commits, 4 tags and folders including datasette\_files, demos, docs and tests.](/static/videos/day-21-datasette-files/frame-265.jpg)
*[4:25](https://www.youtube.com/watch?v=m_CXDoCtn1Q&t=265s) The datasette-files repository*
