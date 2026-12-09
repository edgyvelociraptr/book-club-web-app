# Development Reflection: Little Bookclub App

## Development Approach & Technical Decisions.

When it came down to building this application, I focused on developing a small piece at a time. This allowed me to troubleshoot as I went and made finding errors easier, as it minimized the amount of changes I had made since it was last committed and tested. I started development using a framework similar to our Django and Docker labs. This gave me a really nice starting point for building the application. After the framework, the order I followed for development was settings & database, models & admin site, user pages, automated tests, GitHub Actions testing, and finally the demo file.

There were several technical decisions I made that ultimately shaped the core of this application. First, I used Django's admin page to manage certain aspects of the application. Since I wanted only the admin to handle closing voting and finalizing a scheduled meeting, I had these features exist in the admin site. The admins would already be accessing it to add new users, so it saved some development time by not having to build out these pages in my application. Next, I used plain Django templates for this version of the application. The pages I had wanted to implement only required forms and buttons, so I did not need to add front-end code. Some JavaScript features could be nice to add in a later iteration. Lastly, I implemented a rule that users could vote only once, using a unique constraint. This allows my rule to hold even if a bug is introduced. A check in the application could be skipped or break, but the database will reject a duplicate vote regardless of what the code does.

## Changes from Milestone 1

The plan that I had for Milestone 1 contained more elements than I was able to develop. Each of these changes was made to ensure that I had a working application and that it was well tested. These changes included:

- **No Public Library Lookup:** I was not able to get the feature developed to retrieve book details from an outside database. Currently, the book club members have to enter the title, author, and page count manually. I had hoped to implement the ability to search for a title and automatically pull the needed fields.
- **RSVP & Spoiler-Safe Discussion:** I had these features as potential additions to improve the application's usability. However, I decided not to pursue them and focus on the core application features.
- **Admin Features:** For closing voting and scheduling meetings, I had that as a process within the admin site instead of building out additional pages.

## Security Considerations & Implementations

I used the misuser stories we developed in Milestone 1 as a "checklist" for security.

- **Unauthorized Access:** Each page within the application requires the user to be logged in to access. The admin(s) are also the only accounts that can create new users.

- **Forged Request:** The voting accepts only POST requests, so another website cannot submit a vote for a logged-in member. Each form also carries a CSRF token to aid in that prevention. Django has these security options built into its framework.

- **Script Injection:** Since I used Django forms, if a user attempts to insert anything with a script tag, it is treated as plain text and will not run.

- **Multiple Votes:** There is a unique constraint, so the database will not allow members to vote on the same book more than once.

- **Leaked Secrets:** The secret key and database settings are not hardcoded into this application and utilize environment variables for the local machine.

One initial mistake I made was that this project started using a hardcoded SECRET_KEY, and the db.sqlite3 file was committed to my GitHub repo. I ended up moving the key into the environment and removed that file from being tracked when I made new commits. However, because I had them committed at one point, they still exist in GitHub's version history. The risk is low, but it did illustrate to me that secrets need to stay out of anything I commit, as deleting them will not entirely remove them.

Another element that is currently unprotected is the limit on the number of login attempts a user can make. Currently, the only thing slowing down repeated password guesses is Django's password validators. I did mention this issue as a limitation as well.

## Testing Approach & Findings

For testing, I included tests for when both a legitimate user and a misuser attempt to use a feature. There are automated tests for the legitimate user, including the ability to log in, vote on a suggestion, propose a new book, and ensure the home page displays information properly. The tests for the misuser include incorrect passwords, anonymous access, voting more than once per book, voting after a proposal has been decided, an invalid page count, and a script injected into the form. These tests currently run each time there is a push to GitHub, and each is documented within [docs/TESTING.md](docs/TESTING.md).

## Challenges, Solutions, Lessons Learned, & Limitations

This application still has a couple of limitations. I was not able to implement the RSVP and discussion features that I had initially hoped to. This application also does not prevent repeated failed login attempts by an authorized user attempting to brute-force access to the application. Meeting times are also listed in UTC rather than CST or the user's local time, and admins must use the Django admin site instead of custom pages. I did not deploy my application online either, as I chose to focus on making the Docker setup as reliable as I could. I made sure my README included the necessary information to start the application successfully, along with demo data to showcase and test its features.