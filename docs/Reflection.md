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

The plan that I had for Milestone 1 contained more elements than I was able to develope. These included:
