# Little Bookclub App

- **Choose the next group read.** Members can propose books and vote on their favorite, so the next pick is settled fairly and nothing gets lost in the group chat.
- **Plan the meeting.** The date, the location, and who's hosting live in one accessible place that everyone can access.
- **Discuss without spoilers.** Members can share how far they've read, so the conversation unfolds at each reader's own pace without any spoilers.

My goals with this application are to help my little bookclub (and maybe others) run and schedule their meetings from one application. This application will be able to 1) choose the next group read 2) schedule meetings/formalize planning and 3) provide a forum to discuss as they read without having to worry about potential spoilers.

With our group it seems that a lot of the planning tends to utilize groups texts and just remembering. This can easily lead to issues as planning texts can easily get buried and people can easily forget what was said or set-up. Book suggestions can get buried, the voting process can be a bit scattered, the location or who is hosting can be forgotten, and members tend to read at different speeds and start at different times. The goal of this application is to give members a structured space for all of that information to live. 

## What features are currently avaliable
 
- **Log in and out.** Every page requires an active account to access. New accounts can be created by a club admin.
- **Propose a book.** Book club members are able to enter a book title, author, and total page count. Invalid inputs, such as having a page count of 0, is denied and will prompt for a real value.
- **Vote.** Each book club member can now vote once for each open book proposal. Proposals are listed with their total vote counts with the most votes showing first in the list
- **Home page.** Shows the current selected book and the next scheduled meeting (date, time, location, and host).
- **Club admin tools.** Admins can use the Django admin site to add members, close voting by setting the status to **Winner**, and schedule upcoming meetings.

## Installation

You only need [Docker](https://www.docker.com/) installed.
 
```bash
git clone https://github.com/edgyvelociraptr/book-club-web-app.git
cd book-club-web-app/webservices
docker compose build
docker compose run --rm app python manage.py migrate
docker compose run --rm app python manage.py createsuperuser
```

## Getting Started

To run the app, from the `webservices` folder:
 
```bash
docker compose up
```

Then proceed to access http://localhost:8000/ via your local browser and login with the account information you created. 

An admin should be able to access the site: http://localhost:8000/admin.

### Demo Accounts & Data
There is an included file that contains some basic data that can be utilized to test out the features of the application. In order to use this data, load the demo data while the app is running. In a second terminal (within the `webservices` folder) run the following command:

```bash
docker compose run --rm app python manage.py seed_demo
```

This data will create four accounts, three unique book sugestions, a couple existing votes, and an upcoming meeting. 

| Username | Role | Password |
|---|---|---|
| `demo_admin` | Admin (can open `/admin/`) | `BookClubDemo-2026` |
| `Mikayla` | Member | `BookClubDemo-2026` |
| `Cayley` | Member | `BookClubDemo-2026` |
| `Kate` | Member | `BookClubDemo-2026` |

These accounts and their shared passsword is intended for local demons only. This demo is not to be ran on a public server. 

### Setting up a new book club (admin)
 
Go to http://localhost:8000/admin/ and log in with the superuser account you created.
 
1. **Add members:** Go to **Users** and add a new user for each book club member. "Staff status" should remain unchecked for regular members.
2. **Close voting:** Open a new proposal and update its **Status** to **Winner**. This will allow the book to become the current read on the home page. That book will then disappear from the list of open proposals.
3. **Schedule a meeting:** Go to **Meetings** and add a new entry containing: a date in the future, a location, and (optionally) a host. The home page will then show the upcoming meeting once scheduled. The times diplayed are entered and displayed in UTC.

### Using the app (members)
 
1. Log in at http://localhost:8000/.
2. Use **Propose a book** to suggest a title, then **Proposals** to see the current list of suggestions and to cast your vote.
3. Use **Home** to see the current book and details for the next meeting.

## Testing
 
Run the automated tests (from the `webservices` folder):
 
```bash
docker compose run --rm app python manage.py test
```

There are 11 tests that covers the following:
 
- **Normal use:** such as logging in, voting, proposing a book, and the home page showing the current book and the next meeting.
- **Misuse:** succh as wrong passwords, anonymous access to protected pages, voting twice, voting on a proposal that is already decided, a page count of 0, and attempting to inject a  script into a book title.

The same tests run automatically on every push through GitHub Actions (`.github/workflows/ci.yml`). See the latest runs on the [Actions page](https://github.com/edgyvelociraptr/book-club-web-app/actions). The full list of tests with expected and actual results is in [docs/TESTING.md](docs/TESTING.md).

The user stories and mis-user stories behind these decisions are in [docs/README.md](docs/README.md).

## Security
 
- **Authentication.** Each page with the app requires the user to be logged in. Anonymous visitors will be redirected to the login page.
- **Authorization.** Only the admin have the abilities to create accounts, open the Django admin site, close voting, and schedule upcoming meetings.
- **One vote per member.** The application enforces that a member may only vote once per proposal.
- **Input validation.** The submission form will validate entries that do not meet the requirements. For example it will reject submissions with empty titles and page counts below 1.
- **Cross-site scripting.** A title like `<script>` shows up as text and is never run. This will prevent cross-site scripting attempts
- **Forged requests.** Each form includes a CSRF token and voting will only accept POST requests only. These two protections come from the Django framework. 
- **Secrets.** The secret key and database settings come from environment variables instead of being hard-coded into the application.
 
The user stories and mis-user stories behind these decisions are in [docs/README.md](docs/README.md).
 
## Known limitations
 
- **No spoiler-safe discussion yet.** There is currently no functionality for denoting current reading position or have discussions. 
- **No RSVPs.** Members can't currently confirm that they will be able to attend the future meeting.
- **No login rate limiting.** Repeated failed logins are not stopped so someone could attempt to brute force accounts.
- **Admin tasks use the Django admin site.** Closing voting and scheduling meetings don't have their own pages in the app and require using the Django Admin site. 
- **Times are in UTC.** Meeting times are entered and shown in UTC rather than the local time.
- **Book details are typed in by hand.** Book details currently require manual input.
- **Demo accounts share one password.** `seed_demo` is meant for local demos only.

## Reflection

The reflection for Milestone 2 can be found in [docs/Reflection.md](docs/Reflection.md).

## License

The MIT License (MIT)

Copyright (c) Mikayla Powell (2026)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
