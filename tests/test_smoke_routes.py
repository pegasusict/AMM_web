import unittest


class SmokeRoutesTest(unittest.TestCase):
    def test_app_import_and_critical_routes_registered(self):
        from AMM_web.AMM_web import app
        from AMM_web.routes import (
            ADMIN_USERS_ROUTE,
            FILE_EDIT_ROUTE,
            SEARCH_ROUTE,
            TRACK_DETAIL_ROUTE,
            TRACK_EDIT_ROUTE,
        )

        routes = set(app._unevaluated_pages.keys())
        self.assertIn(SEARCH_ROUTE.strip("/"), routes)
        self.assertIn(ADMIN_USERS_ROUTE.strip("/"), routes)
        self.assertIn(TRACK_DETAIL_ROUTE.strip("/"), routes)
        self.assertIn(TRACK_EDIT_ROUTE.strip("/"), routes)
        self.assertIn(FILE_EDIT_ROUTE.strip("/"), routes)

    def test_dynamic_routes_have_load_events(self):
        from AMM_web.AMM_web import app

        # Each dynamic route should run server check + entity load.
        for path in (
            "/tracks/1",
            "/albums/1",
            "/persons/1",
            "/files/1",
            "/labels/1",
            "/tracks/1/edit",
            "/albums/1/edit",
            "/persons/1/edit",
            "/files/1/edit",
            "/labels/1/edit",
        ):
            load_events = app.get_load_events(path)
            self.assertGreaterEqual(
                len(load_events),
                2,
                msg=f"Expected at least 2 load events for {path}, got {len(load_events)}",
            )

    def test_critical_pages_render_without_exceptions(self):
        from AMM_web.pages import (
            admin_users,
            search,
            track_detail,
            track_edit,
        )

        # Dynamic pages must be callable without args during compile.
        self.assertIsNotNone(search())
        self.assertIsNotNone(admin_users())
        self.assertIsNotNone(track_detail())
        self.assertIsNotNone(track_edit())


if __name__ == "__main__":
    unittest.main()
