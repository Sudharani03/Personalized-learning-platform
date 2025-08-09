import React, { useEffect } from "react";
import securelocalstorage from "react-secure-storage";
import { useNavigate } from "react-router-dom";

// ProtectedRoute component restricts access to authenticated users only
const ProtectedRoute = ({ children }) => {
  // Retrieve user info from secure local storage
  const userInfo = securelocalstorage.getItem("userInfo");
  const navigate = useNavigate();

  // Redirect to login if user is not authenticated
  useEffect(() => {
    if (!userInfo) {
      navigate("/");
    }
  }, [userInfo, navigate]);

  // Render children if authenticated, otherwise null
  return userInfo ? children : null;
};

export default ProtectedRoute;
