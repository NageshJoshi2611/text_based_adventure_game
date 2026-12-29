import unittest
from unittest.mock import patch

import main


class AdventureGameTests(unittest.TestCase):
    def setUp(self):
        main.ROOMS["entrance"]["items"] = ["map"]
        main.ROOMS["library"]["items"] = ["brass key"]
        main.ROOMS["kitchen"]["items"] = ["lantern"]
        main.ROOMS["garden"]["items"] = ["silver coin"]
        main.ROOMS["workshop"]["items"] = ["iron gear"]
        self.state = {
            "room": "entrance",
            "inventory": [],
            "flags": {
                "vault_unlocked": False,
                "secret_path_open": False,
                "coin_placed": False,
                "game_over": False,
            },
            "ending": None,
        }

    def test_at_least_eight_rooms(self):
        self.assertGreaterEqual(len(main.ROOMS), 8)

    def test_take_item_adds_to_inventory(self):
        self.state["room"] = "library"
        result = main.take_item(self.state, "brass key")
        self.assertIn("brass key", self.state["inventory"])
        self.assertIn("picked up", result)

    def test_locked_vault_does_not_open_without_key(self):
        self.state["room"] = "cellar"
        result = main.move_player(self.state, "north")
        self.assertIn("locked", result.lower())
        self.assertEqual(self.state["room"], "cellar")

    def test_key_unlocks_vault(self):
        self.state["room"] = "cellar"
        self.state["inventory"].append("brass key")
        main.use_item(self.state, "brass key")
        self.assertTrue(self.state["flags"]["vault_unlocked"])

    def test_quit_gives_abandoned_ending(self):
        result = main.process_command(self.state, "quit")
        self.assertTrue(self.state["game_over"])
        self.assertEqual(self.state["ending"], "quit")
        self.assertIn("ENDING 3", result)

    def test_unknown_command_is_handled(self):
        result = main.process_command(self.state, "dance")
        self.assertIn("do not understand", result)


if __name__ == "__main__":
    unittest.main()
