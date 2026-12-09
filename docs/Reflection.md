# Development Reflection: Little Bookclub App
Submit a 2–3-page reflection discussing:

Your development approach and major technical decisions.

Changes from Milestone 1, if any.

Security considerations and implemented safeguards.

Testing approach and important findings.

Challenges, solutions, lessons learned, and remaining limitations.

Focus on your reasoning and experiences rather than repeating the demonstration.

## Development Approach & Technical Decisions.

When it came down to the building of this application I focused on developing a small piece at a time. This allowed me to troubleshoot as I went and made finding errors easier as it minimized the amount of changes I had made since it was last committed and tested. I stared the development using simimlar framework to our Django and Docker labs. This gave me a really nice starting point to build the application from. After the framework the order I followed for developmemt was settings & database, models & admin site, the user pages, the automated tests, the GitHub Actions testing, and finally the demo file. 

There were several technical desicions I made that ended up shaping the core of this application. First, I utilized Django's admin page to manage some elements of the application. Since I wanted only the admin to handle closing voting and finalizing a scheduled meeting I had these features to exist in the admin site. The admins would already be accessing it to add new users so it saved some development time by not building out these pages within my application. Next, I used plain Django templates for this version of the application. The pages I had wanted to implement only required forms and buttons so I did not need to add front-end code. There are some JavaScript features that could be nice to add in a later iteration. Lastly, I did implement a rule that users would only be able to vote a single time using a unique constraint. This allows my rule to hold even if there some sort of bug introduced. A check in the application could be skipped or break somehow, but the database will refuse a duplicate vote inspite of what the code does.

## Changes from Milestone 1

The plan that I had for Milestone 1 contained more elements than I was able to develop. Each of these changes made where to ensure that I got a working application and that is well-tested. These changes included:

- **No Public Library Lookup:** I was not able to get the feature developed to retrieve book details from an outside database. Currently the book club members have to type in the title, author, and page count manually. I had hoped to implement the ability to search a title and be able to pull the needed fields automatically.
- **RSVP & Spoiler-Safe Discusion:** I had these features as potential additionals that would add more usability into the application. However, I decided not to pursue them and focus on the core application features. 
- **Admin Features:** For closing voting and scheduling meetings I had that as a process within the admin site instead of building out additional pages. 

## Security Considerations & Implementations

I utilized the mis-user stories we developed from Milestone 1 as a "checklist" when it came to security. 

- **Unauthorized Access:** Each page within the application requires the user to be logged in to access. The admin(s) are also the only accounts with the ability to create new users.

- **Forged Request:** The voting accepts only POST request so another website cannot submit a vote for a logged-in member. Each form also carries a CSRF token to aid in that prevention. Django has these security options built into it's framework. 

- **Secript Injection:** Since I used Django forms, if a user attempts to insert anything with a script tag it is treated as plain text and will not run.

- **Multiple Votes:** There is a unique constraint so the database will not accept any members from voting on the same book more than once.

- **Leaked Secrets:** The secret key and database settings are not hardcoded into this application and utilize environment variables for the local machine. 

One initial mistake I had was that this project had started using a hardcoded SECRET_KEY and the db.sqlite3 file were commited into the my GitHub repo. I ended up moving the key into the environment and removed that file from continuing to be tracked when I made new commits. However because I had them commited at one point, they do still exist within the version history of GitHub. The risk is low, but it did illustrate to me that secrets need to stay out of anything I commit as deleting them will not entirely remove them. 

Another element that is currently unprotected is limiting the number of login attempts a user can make. Currently the only thing slowing down repeated password guesses is Django's password validators. I did mention this issue as a limitation as well.

## Testing Approach & Findings

For testing, I did include tests for when both a legitimate user and a miuser attempts to utilize a feature. There are automated tests for the legitmate user include the ability to login, voting on a suggestion, proposing a new book, and ensuring the home page displayed information properly. While the tests for the misuser included wrong passwords, anonymous access, voting more than once per book, voting after a proposal has been decided, a invalid page count is given, and if a script injection is added to the form. These tests currently run each time there is a push to GitHub and each is documented within [docs/TESTING.md](docs/TESTING.md).

## Challenges, Solutions, Lesson Learned, & Limitations

This application does have a couple of limitations still. I was not able to implement the RSVP and discussion features that I had initially hoped to. This application also does not prevent repeated failed login attemps against an authorized user attempting to brute force into the application. Meeting times are also listed in UTC instead of CST or the local time of the user accessing the app and the admin's have to user the Django admin site instead of custom pages. I did not deploy my application online either as I chose to focus on making the Docker setup as reliable as I could. I made sure that my README contained the needed information to startup the application successfully and some demo data that can be used to showcase and test the application features. 