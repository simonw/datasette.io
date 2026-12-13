---
title: 'Sign in with Bluesky for Datasette, plus an introduction to Datasette permissions'
video_id: f6HoRQdFVXw
duration: "4:05"
---

I'm going to talk about how [Datasette](https://datasette.io/) handles user authentication via third-party providers and introduce a brand new plugin called [datasette-auth-atproto](https://github.com/datasette/datasette-auth-atproto), which lets you sign into Datasette using a [Bluesky](https://bsky.app/) account.

![The PyPI page for datasette-auth-atproto 0.1, described as "Sign in to Datasette with Bluesky and the Atmosphere ecosystem". The installation section says the plugin works with Datasette 0.65.x and Datasette 1.0a48 or later.](/static/videos/day-12-bluesky/frame-005.jpg)
*[0:05](https://www.youtube.com/watch?v=f6HoRQdFVXw&t=5s) datasette-auth-atproto 0.1 on PyPI*

First, let's review the most basic form of Datasette authentication. If you run `datasette` against a file and add `--root`, Datasette gives you a magic URL which you can paste into your browser and it will sign you in as the root user.

![A terminal running datasette pelicans.db --root. The first line of output is a URL on 127.0.0.1:8001 at /-/auth-token with a long token, followed by the server startup messages.](/static/videos/day-12-bluesky/frame-020.jpg)
*[0:20](https://www.youtube.com/watch?v=f6HoRQdFVXw&t=20s) `datasette pelicans.db --root` prints a one-time sign-in URL*

Datasette's root user is just a user that has all of the permissions available to it. So it's very convenient for when you're working on your local machine and you want to use features like modifying data or otherwise administrating the server.

![The Datasette homepage listing the pelicans database and its observations, species and users tables. The menu at top right is open and says "Signed in as root", with Jump to, Create API token and Log out.](/static/videos/day-12-bluesky/frame-025.jpg)
*[0:25](https://www.youtube.com/watch?v=f6HoRQdFVXw&t=25s) Signed in as root*

When you're deploying Datasette in production, you probably don't want everyone working as root. And there are a bunch of plugins that you can use to help achieve this. One of them you may have seen before: this is [datasette-auth-github](https://github.com/simonw/datasette-auth-github), which is a plugin that lets you sign in using a GitHub account. And I run that on the [agent.datasette.io](https://agent.datasette.io/) demo. If you click sign in with GitHub here, it sends you to your GitHub account, says this wants to access you as simonw. You click that button, you're redirected back and now I'm signed in as simonw.

![A GitHub page headed "Authorize agent-datasette-io". It says agent-datasette-io by Simon Willison wants to access your simonw account, asking for read-only access to email addresses, with Cancel and Authorize simonw buttons. Authorizing will redirect to https://agent.datasette.io.](/static/videos/day-12-bluesky/frame-060.jpg)
*[1:00](https://www.youtube.com/watch?v=f6HoRQdFVXw&t=60s) GitHub asking to authorize the agent.datasette.io demo*

That's a really good plugin for authentication. It does have one disadvantage, which is that you have to go to github.com and create an OAuth app and fill in this form, and it's not the greatest burden in the world but it is a little extra step of friction.

![GitHub's Developer Settings page "Register a new OAuth app", a form with fields for Application name, Homepage URL, Application description and Redirect URI, plus checkboxes including Enable Device Flow and Expire user access tokens.](/static/videos/day-12-bluesky/frame-076.jpg)
*[1:16](https://www.youtube.com/watch?v=f6HoRQdFVXw&t=76s) The form datasette-auth-github needs you to fill in first*

The new Sign in with Bluesky plugin doesn't have that problem at all. So let's demonstrate it right now. I've got my Datasette instance running here. I'm going to install `datasette-auth-atproto`. And I'm going to restart it. This time I'm not going to use the `--root` option. And now if I navigate here, you can see I'm signed out, but there is a new option in the menu here that says Sign in with Bluesky.

![The Datasette homepage, signed out. The menu at top right is open with two items: Jump to and Sign in with Bluesky.](/static/videos/day-12-bluesky/frame-100.jpg)
*[1:40](https://www.youtube.com/watch?v=f6HoRQdFVXw&t=100s) The new menu item, with no configuration needed*

If I click that, it'll ask me for my Bluesky handle. Now Bluesky is a decentralized social network, so this could redirect you to wherever you've chosen to host your personal data server. For most people that'll be the regular Bluesky app.

![A Datasette page headed "Sign in with Bluesky". It says "You'll approve the sign-in on your own account's server". A field labelled Your handle contains simonwillison.net, next to a Sign in button, and below it says "Works with any AT Protocol account."](/static/videos/day-12-bluesky/frame-110.jpg)
*[1:50](https://www.youtube.com/watch?v=f6HoRQdFVXw&t=110s) Entering a Bluesky handle*

I click sign in and it sends me here. I'll sign in with my Bluesky password. If I was signed in already, I wouldn't have to do this. And now it's asking me to grant access to my account, which I click Authorize.

![A bsky.social page with an Authorize dialog over an illustration of a city park. It says "Grant access to your account: @simonwillison.net" and "An application on your device wants to uniquely identify you through your account", with Deny access and Authorize buttons.](/static/videos/day-12-bluesky/frame-125.jpg)
*[2:05](https://www.youtube.com/watch?v=f6HoRQdFVXw&t=125s) Bluesky asking to authorize the sign-in*

It'll send me back, and now I'm signed into that Datasette instance, in this case running on my localhost, as that Bluesky account. This doesn't actually give me anything to do just yet. I can go to the `/-/actor` page or the `/-/actor.json` page and see information about how I've signed in. You'll see that my actor here has an ID, which is an [AT Protocol](https://atproto.com/) DID, and it's got a handle and a display handle, which are the user-facing Bluesky identity that I typed in.

![The /-/actor page in Datasette, with simonwillison.net shown as the signed in user at top right. The JSON has an actor object with id and did both set to did:plc:kft6lu4trxowqmter2b6vg6z, and handle and display both set to simonwillison.net.](/static/videos/day-12-bluesky/frame-147.jpg)
*[2:27](https://www.youtube.com/watch?v=f6HoRQdFVXw&t=147s) The actor created by the plugin, at `/-/actor`*

So now that I've signed in as simonwillison.net, what can I do? This is where Datasette's permission system comes in. We have [extensive documentation](https://docs.datasette.io/en/latest/authentication.html) for how that works. But the most important piece for this thing here is understanding how you can do access permissions in the `datasette.yml` configuration file.

![The Datasette documentation section "Access permissions in datasette.yaml". It says simple visibility permissions use "allow" blocks in the root, database, table and query sections, and under "Access to an instance" shows an example with allow: id: root.](/static/videos/day-12-bluesky/frame-170.jpg)
*[2:50](https://www.youtube.com/watch?v=f6HoRQdFVXw&t=170s) [Access permissions in datasette.yaml](https://docs.datasette.io/en/latest/authentication.html\#access-permissions-in-datasette-yaml) in the documentation*

I'm going to say that this pelicans database here can only be accessed by my simonwillison.net user. Let's go back to that actor page. I'll copy this ID here, and then what I'm going to do is I'm going to create a `datasette.yml` file. And here I'm going to say for databases, for the pelicans database, then only allow the user whose ID is that string there.

![The vi editor with datasette.yml open. It has four lines: databases:, pelicans:, allow: and id: did:plc:kft6lu4trxowqmter2b6vg6z, each indented further than the last.](/static/videos/day-12-bluesky/frame-197.jpg)
*[3:17](https://www.youtube.com/watch?v=f6HoRQdFVXw&t=197s) An `allow` block restricting the pelicans database to one actor ID*

Now if I start `datasette` again with that configuration file,

![A terminal showing two commands, vi datasette.yml and then datasette pelicans.db -c datasette.yml, followed by the server startup messages.](/static/videos/day-12-bluesky/frame-203.jpg)
*[3:23](https://www.youtube.com/watch?v=f6HoRQdFVXw&t=203s) Starting Datasette with `-c datasette.yml`*

I do not have permission to access that database because I'm not a user that's on that list.

![The Datasette homepage, signed out. It says 0 tables and "No tables yet". The pelicans database appears only as a Recently visited link.](/static/videos/day-12-bluesky/frame-207.jpg)
*[3:27](https://www.youtube.com/watch?v=f6HoRQdFVXw&t=207s) Signed out, the database is not listed*

But if I sign in with Bluesky again, I've now authenticated and I can see the pelicans database. It has this little lock icon here to indicate that this is a private database which other people can't see.

![The pelicans database page, with simonwillison.net shown as the signed in user. A padlock icon follows the pelicans heading, and each of the observations, species and users tables listed below has a small padlock next to its name.](/static/videos/day-12-bluesky/frame-218.jpg)
*[3:38](https://www.youtube.com/watch?v=f6HoRQdFVXw&t=218s) Signed in again, the pelicans database has a padlock*

So that's the basic idea behind Datasette's authentication and permission system: you have plugins that do whatever they need to do to identify you. Those plugins then set you up as an actor, so you have a JSON-based document describing your user, and then you can use configuration or other plugins as well to set the rules for what those actors can do and which aspects of Datasette they can interact with.
