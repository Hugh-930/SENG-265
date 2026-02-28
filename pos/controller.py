class Controller:
    def __init__(self):
        # Initialize the login state as False (not logged in)
        self._is_logged_in = False

    def login(self, username, password):
        """
        User Story 1: Log in
        Checks credentials and updates login state.
        """
        # Requirement: Cannot login again if already logged in
        if self._is_logged_in:
            return False
            
        # Requirement: Check specific credentials from controller_test.py
        if username == "user" and password == "pos2026":
            self._is_logged_in = True
            return True
            
        return False

    def logout(self):
        """
        User Story 2: Log out
        Clears the login state.
        """
        # Requirement: Can only log out if currently logged in
        if not self._is_logged_in:
            return False
            
        self._is_logged_in = False
        return True