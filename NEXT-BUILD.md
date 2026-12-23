# Scrobble 1.0.65

Branch: `feature/hidden-land-mines`
Workflow: **Yay Everybody iOS Release** (`scrobble-ios-release`)

Replaces Name Dropper in new-game setup with Hidden Land Mines. Ten randomly assigned, fixed traps have a minimum straight-line distance of three board spaces, including diagonals. A valid move hitting a trap stays on the board and its total score (including crosswords and bonuses) is deducted once. Multiple traps on one move do not multiply the penalty. Scores may be negative. Detonated squares remain dark red and cannot explode again. Both players receive an explanation with a large 💥 icon, an explosion sound, and a maximum-intensity 0.75-second rumble with repeated sharp impacts. Existing sound and haptic settings are respected.

Computer games store their mines with the saved game; the AI search does not inspect them. Multiplayer mines stay in a private server table, resolve when a move is accepted, and are never sent to clients before detonation. Rematches receive new traps. Existing Name Dropper games retain their original rules.

Backend migration has been applied and tested. iOS build and physical-device sound/visual QA remain for the next release. No App Store submission was started. Retains the prior sponsor artwork and October 31 move-highlight / computer-ad-return fixes.

Validation: tests/land-mines.cjs, tests/land-mines.sql, all eight Weird combinations, board switching, Quad Chaos, move-coordinate highlights, own/opponent notices, score feedback, existing release web checks. SQL fixtures roll back automatically.

Suggested What’s New: New Make It Weird option: Hidden Land Mines. Ten secret board spaces can turn your big score into a deduction. Watch your step.

Audio follow-up: compressed and normalized the explosion sample and gave it a dedicated 55% playback level on both native iOS and web fallback. Other effects retain their previous levels. Packaging and signal checks now require the explosion, including after Capacitor sync.

Mine notices remain until OK or a backdrop tap. Cloud refreshes retain the open notice; sponsors and computer turns wait for dismissal. Existing games retain their saved mine layout; ten mines apply to new games.

Setup layout: tighter headings, mode buttons, Weird rows and difficulty cards; shorter rule explanations; smaller recent-player avatars. Modal height includes its padding and both iPhone safe areas, with scrolling retained for smaller screens and enlarged text.

Placement update: at least two of the ten mines are randomly seeded inside the central 7×7 (rows/columns 4–10, zero-based). All mine pairs stay at least three spaces apart. Remaining mines use randomized board-wide placement. Existing games keep their original concealed coordinates; new computer games and multiplayer games/rematches use the revised layout.

Sponsor addition: The Border Smoothie by Señor Pronto, using the final approved artwork and LEAVE YOUR TEETH AT HOME tagline. Fifteen offline sponsors now rotate without consecutive repeats.

Sponsor addition: Sea Ferrets, using the approved comic-book aquarium artwork with quotation marks around the bottom slogan. Fifteen offline sponsors, including The Border Smoothie, now rotate without consecutive repeats.

Sponsor addition: Edible Aquarium Gravel, using the final approved artwork with the smaller detailed bag and no bottom slogan. Fifteen offline sponsors now rotate without consecutive repeats.


November 9 sponsor additions: Fish Skin Pants, Mr. Roboto, and Midtown Underwater Surgery. Uses the final approved artwork for each; all 22 sponsors are bundled offline in the existing nonrepeating rotation. No release version change or App Store submission is part of this asset update.

November 12 sponsor addition for iOS 1.0.68: the approved Used Books artwork joins the offline rotation, bringing it to 23 sponsors. Screeching Monkey Hospice Care and Bratman’s Extra Skinny bring the rotation to 25.

PestSmart brings the iOS 1.0.68 sponsor rotation to 26.

Ankle Watches, Soy Cacahuate, and Basement Clams join the next iOS build, bringing the sponsor rotation to 29.


## December 22 — iOS 1.0.70

Based on iOS 1.0.69 (252), commit 69f67ba. The New Game chooser now stacks Play a Friend and Play the Computer with OR and a back action. Invite a Friend appears before Or play someone you know; one-tap sharing/copying retains the current invitation card as a fallback. Recent opponents still receive the existing secure direct invitation with accept/decline and push handling; all four stackable Weird rules remain available. Prescription Cheese is sponsor 32, bundled offline from the approved portrait art. No older web-site build was merged. The existing two-letter tile endgame database migration was applied and checked on December 22. Device TestFlight QA remains before external submission.


December 23: Naked Workspaces joins the offline sponsor rotation as sponsor 33, using the final approved portrait artwork. No gameplay or release-version change.

December 23: Junior Coroner Home Autopsy Kit joins the offline sponsor rotation as sponsor 34, using the approved flattened-head artwork. No gameplay or release-version change.
