# Test Cases
 
This document will cover the automated tests that are in `webservices/bookapp/tests.py`. These all use Django's test framework, which builds a temporary database for each run. This will keep any of your real data from being modified or deleted.
 
**Run them locally** (from within the `webservices` folder):
 
```bash
docker compose run --rm app python manage.py test
```
 
**Run them in CI:** the same tests run on every push that is made through GitHub. You can find them on the [Actions page](https://github.com/edgyvelociraptr/book-club-web-app/actions).
 
**Unresolved failures:** none. All 11 tests pass.
 
## Normal use (positive tests)
 
| Test | What it checks | Expected result | Actual | Covers |
|---|---|---|---|---|
| `test_member_can_vote` | A logged-in member votes for an open proposal | One vote is saved for that proposal | Pass | Vote on a proposed book |
| `test_member_can_propose_a_book` | A logged-in member submits the propose form with valid input | The book and a proposal by that member are created | Pass | Propose a book |
| `test_home_shows_current_book` | The home page after a proposal is marked Winner | The winning book's title is shown | Pass | See the current book |
| `test_home_shows_next_meeting` | The home page with an upcoming meeting | The meeting's location is shown | Pass | See the upcoming meeting |

## Misuse and invalid input (negative tests)
 
| Test | What it checks | Expected result | Actual | Covers |
|---|---|---|---|---|
| `test_member_can_vote_only_once` | The same member cannot vot twice on one proposal | Only one vote is allowed | Pass | Denying multiple votes |
| `test_cannot_vote_on_completed_proposal` | A vote cannot be fore a proposal that already won | 404 response; no vote stored | Pass | Voting after a decision is made |
| `test_anonymous_vote_is_rejected` | A vote cannot be made from someone not logged in | 302 redirect to login; no vote allowed | Pass | Unauthorized access |
| `test_anonymous_user_is_redirected_from_home` | A logged-out visit to the home page | Redirect to the login page with `?next=/` | Pass | Unauthorized access |
| `test_wrong_password_is_rejected` | Login attempt with a wrong password | Login fails | Pass | Password guessing |
| `test_zero_page_count_is_rejected` | Propose book with a page count of 0 | No book created and submission denied | Pass | Invalid input |
| `test_script_in_title_is_escaped` | A title containing a `<script>` tag | The tag appears as escaped text | Pass | Script injection |