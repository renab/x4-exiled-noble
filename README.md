# Exiled Noble 0.34

A custom X4 Foundations start by Renab for Star Wars Interworlds. Begin in Nazzri and rebuild House Kaelith through privateering and service to the Hapan Court.

## Installation

Use X4 8.00 and SW Interworlds 0.91. Extract [Renab-Exiled-Noble-0.34.zip](Renab-Exiled-Noble-0.34.zip) into the X4 extensions directory. Check that the folder contains `renab_exiled_noble/content.xml`. Enable Exiled Noble, restart X4 and load your existing Exiled Noble save or start a new campaign. Fleet Doctrine is optional.

## Hapan Corsair

On this start, the same trait applies at the player helm, to ships serving a player-owned ship commander, to player fleet leaders with an operational ship subordinate, and to privateer captains running Capture ships. Unassigned AI ships outside those groups, drones, laser towers and stations do not get the fleet bonus.

- Interworlds determines when a bailout roll is allowed. The trait multiplies the calculated chance by four once, capped at 50% per roll. A success can evacuate only part of the crew.
- A failed qualifying attack roll adds one point of intimidation, up to 12. The reduction in effective morale is shared by all eligible attackers against that pilot. It expires 60 seconds after the last qualifying attack roll.
- Surrender demands benefit from existing intimidation but cannot build or refresh it. Travel disruption alone does not count as a hit.
- The first qualifying fleet attack roll adds an entry under Hapan Corsair in the general logbook.

Run `python tests/test_corsair.py` for offline checks. The package contains the extension only. Game files and Interworlds are not included.
