---
title: 'sqlite-utils migrations, for repeatably applying schema changes to a SQLite database'
video_id: cHWTj4e5B2Q
duration: "5:02"
---

I'm going to demonstrate how [sqlite-utils](https://sqlite-utils.datasette.io/), my combined CLI tool and Python library for manipulating SQLite databases, handles database migrations. That's a way of applying repeatable changes to SQLite database files to create and modify schemas and keep everything in sync.

![The Database migrations page of the sqlite-utils documentation. It says sqlite-utils includes a migration system for applying repeatable changes to SQLite database files, followed by a Defining migrations section.](/static/videos/day-10-migrations/frame-005.jpg)
*[0:05](https://www.youtube.com/watch?v=cHWTj4e5B2Q&t=5s) The [Database migrations](https://sqlite-utils.datasette.io/en/stable/migrations.html) documentation*

First, I'll show how sqlite-utils can be used to create databases. I can say `sqlite-utils create-table dogs.db`, I'm going to create a table called `dogs`: `id integer`, `name` that's a `text`, and an `age` that's an `integer` as well. And I'll say that the primary key should be `id` and hit enter and it's now created a dogs database.

If I say `sqlite-utils dump`, you can see the schema of that database. That's fine.

![A terminal. The command sqlite-utils create-table dogs.db dogs id integer name text age integer --pk id, then ls showing dogs.db, then sqlite-utils dump dogs.db printing a CREATE TABLE dogs statement with id INTEGER PRIMARY KEY, name TEXT and age INTEGER.](/static/videos/day-10-migrations/frame-040.jpg)
*[0:40](https://www.youtube.com/watch?v=cHWTj4e5B2Q&t=40s) Creating a table, then dumping the schema*

You can also do things like `sqlite-utils add-column dogs.db dogs`, like, let's do `fave_food text`. And now if we dump that out again, there's a `fave_food` column that's been added at the end.

![sqlite-utils dump dogs.db again. The CREATE TABLE dogs statement now ends with a fave\_food TEXT column.](/static/videos/day-10-migrations/frame-055.jpg)
*[0:55](https://www.youtube.com/watch?v=cHWTj4e5B2Q&t=55s) The `fave_food` column added by `add-column`*

sqlite-utils has had these features for quite a while. What's new is you can now create a migrations file to record the sequence of changes you make to create that database. Let's do one of those now.

We can run the same command that we ran earlier, the `sqlite-utils create-table` command, and then at the end we add `--record`. This time, instead of creating that table, it will record a migration. And it's done that in a file called `migrations.py`.

![The create-table command run with --record on the end. The output says Created migration set "day10" in migrations.py, shows a create\_table\_dogs function decorated with @migrations(), and ends dogs.db not found - validated against an empty database.](/static/videos/day-10-migrations/frame-075.jpg)
*[1:15](https://www.youtube.com/watch?v=cHWTj4e5B2Q&t=75s) `--record` writes a migration instead of creating the table*

sqlite-utils migrations are always Python files called `migrations.py` with a sequence of functions in, like this. Here we've got one function called `create_table_dogs` and it creates a table called `dogs` with those columns that we asked for.

Let's do the add column thing that we did earlier as well. And again we'll add `--record`. And now, if we look at that migrations file, it's got two migration functions. The first one creates a table, and the second one adds that column.

![The end of migrations.py in the terminal: migrations = Migrations("day10"), then a create\_table\_dogs function calling db.table("dogs").create(...) and an add\_column\_dogs\_fave\_food function calling db.table("dogs").add\_column("fave\_food", "text").](/static/videos/day-10-migrations/frame-105.jpg)
*[1:45](https://www.youtube.com/watch?v=cHWTj4e5B2Q&t=105s) `migrations.py` with two migration functions*

But we still don't have a database. Let's run this: `sqlite-utils migrate`. And then we're going to call it `dogs.db`. And we now have a `dogs.db` database.

![The command sqlite-utils migrate dogs.db, followed by ls listing dogs.db and migrations.py.](/static/videos/day-10-migrations/frame-115.jpg)
*[1:55](https://www.youtube.com/watch?v=cHWTj4e5B2Q&t=115s) `sqlite-utils migrate dogs.db` creates the database*

Let's open that up in Datasette to see what it looks like. Here's our database with the schema that we were expecting.

![The dogs table in Datasette with columns id, name, age and fave\_food and 0 records. The table schema below shows the CREATE TABLE statement.](/static/videos/day-10-migrations/frame-120.jpg)
*[2:00](https://www.youtube.com/watch?v=cHWTj4e5B2Q&t=120s) The new `dogs` table in Datasette*

The reason migrations are useful is they let you record a sequence of changes that you can apply to different copies of the same database. This is particularly useful if you build software to be distributed to other people, or if you're working on a development team where everyone has their own copy of the data, and you've got QA instances and staging instances and live instances, all of which need to eventually apply those same changes to get up to the current version. I'll demonstrate that now.

As a reminder, we've got our dogs database, which actually has our `create_table_dogs`. It's also got this other table in, called `_sqlite_migrations`, which is how it records which migrations have been applied.

![sqlite-utils schema dogs.db. It prints a CREATE TABLE for \_sqlite\_migrations with id, migration\_set, name and applied\_at columns, a unique index on migration\_set and name, and the CREATE TABLE for dogs.](/static/videos/day-10-migrations/frame-150.jpg)
*[2:30](https://www.youtube.com/watch?v=cHWTj4e5B2Q&t=150s) The `_sqlite_migrations` table records what has been applied*

Actually let's insert some data. I'm going to say `sqlite-utils insert dogs.db` and I actually want to give it some JSON. I'll do name Cleo, age 11, like this. And if I pipe that into `sqlite-utils insert dogs.db dogs` and then hyphen to say read from standard input.

![The command echo '{"name": "Cleo", "age": 11}' piped into sqlite-utils insert dogs.db dogs -](/static/videos/day-10-migrations/frame-175.jpg)
*[2:55](https://www.youtube.com/watch?v=cHWTj4e5B2Q&t=175s) Inserting a row from JSON on standard input*

And now if I run Datasette again, you can see that we have a dog called Cleo who's 11 years old.

So now I'm going to create a copy of that database called `dogs2.db`, and now we're going to add another migration. This time let's add a column called `fave_toy`. It's going to be a text column and we'll record that. We can use `-R`, which is a shortcut for `--record`. Here we go, we've got another column in here.

![The command sqlite-utils add-column dogs.db dogs fave\_toy text -R. The output shows a new add\_column\_dogs\_fave\_toy migration function and the line Validated against dogs.db.](/static/videos/day-10-migrations/frame-200.jpg)
*[3:20](https://www.youtube.com/watch?v=cHWTj4e5B2Q&t=200s) Recording a third migration with `-R`*

If I do `sqlite-utils schema dogs.db dogs`, it'll show me that in both of our databases we have the same schema and it doesn't have this new column.

![sqlite-utils schema run against the dogs table in dogs.db and then dogs2.db. Both print the same CREATE TABLE statement, ending with fave\_food TEXT and no fave\_toy column.](/static/videos/day-10-migrations/frame-210.jpg)
*[3:30](https://www.youtube.com/watch?v=cHWTj4e5B2Q&t=210s) Neither database has the new column yet*

Now if I run `sqlite-utils migrate dogs.db`, you can see that that one now has `fave_toy`. `dogs2` does not. If I run the migrate command one more time, this time against `dogs2.db`, that database has caught up.

Checking back in Datasette, there's a hidden table, Datasette hides tables that begin with an underscore, called `_sqlite_migrations`, and we can look at that and see here are the migrations that we've run and when we ran them, in order.

![The \_sqlite\_migrations table in Datasette with three rows, all in the day10 migration set: create\_table\_dogs, add\_column\_dogs\_fave\_food and add\_column\_dogs\_fave\_toy, each with an applied\_at timestamp.](/static/videos/day-10-migrations/frame-240.jpg)
*[4:00](https://www.youtube.com/watch?v=cHWTj4e5B2Q&t=240s) The three applied migrations in `_sqlite_migrations`*

The concept of migration sets is useful because it means you can have more than one collection of migrations. For example, if you've got Datasette running against several different plugins, each of which manage migrations in their own way.

Migrations can be applied via the command line, but they're also available to be used within applications that need to manage their own database. The best example of that is probably my [LLM](https://llm.datasette.io/) tool. LLM has a `migrations.py` file, it's part of the package that you install. And you can see it's got a whole bunch of migrations that created the initial table, transformed the primary key, it added a foreign key, did all sorts of transformations.

![llm/migrations.py on GitHub. The code shows migration functions m002\_id\_primary\_key, m003\_chat\_id\_foreign\_key and m004\_column\_order, and a symbols panel lists more, from m001\_initial onwards.](/static/videos/day-10-migrations/frame-270.jpg)
*[4:30](https://www.youtube.com/watch?v=cHWTj4e5B2Q&t=270s) LLM's [migrations.py](https://github.com/simonw/llm/blob/main/llm/migrations.py) on GitHub*

There are actually 27 migrations in this application now. And that means that anytime you upgrade LLM, when you start the application, it will migrate your database in place. It will upgrade that database so that it works with the latest schema, no matter what previous version you had, since it knows exactly which migrations it needs to apply.

So that's sqlite-utils migrations. If you're working with SQLite in a production environment or collaborating with other people, I think being able to record and control the way you evolve your schema is really important.
