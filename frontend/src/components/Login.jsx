import React, { useEffect, useState } from "react";
import { auth, provider, signInWithPopup } from "../utils/Firebase";
import secureLocalStorage from "react-secure-storage";
import googleIcon from "../assets/google-icon.svg";
import { Button, Input, message } from "antd";
import { signInWithEmailAndPassword } from "firebase/auth";
import { login } from "../utils/ApiUrls";
import axios from "axios";
import { Link, useNavigate } from "react-router-dom";

/**
 * Login component for user authentication.
 * Supports email/password and Google sign-in.
 * @component
 */
const Login = () => {
  // State variables for user input
  const [username, setusername] = useState("");
  const [password, setpassword] = useState("");
  const [loginDisabled, setloginDisabled] = useState(false);
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  /**
   * Validates user input for username/email and password.
   * @param {string} input - The input string to validate.
   * @returns {boolean} True if valid, false otherwise.
   */
  const validateInput = (input) => {
    // Basic validation: no spaces, not empty, length check
    return (
      typeof input === "string" && input.trim() !== "" && input.length <= 100
    );
  };

  useEffect(() => {
    // Disable login if username or password is invalid
    if (!validateInput(username) || !validateInput(password)) {
      setloginDisabled(true);
    } else {
      setloginDisabled(false);
    }
  }, [username, password]);

  const handleLogin = async () => {
    console.log(username, password);
    setLoading(true);
    try {
      const response = await axios.post(login, {
        username,
        password,
      });
      console.log(response);
      message.success("Login successful!");
      secureLocalStorage.setItem("userInfo", JSON.stringify(response?.data?.user));
      window.location = "/home";
    } catch (error) {
      console.log(error);
      message.error(error?.response?.data?.detail || "Login failed!");
    } finally {
      setLoading(false);
    }
  };

  /**
   * Handles Google sign-in using Firebase popup.
   * Logs success and error events.
   */
  const handleGoogleSignIn = async () => {
    try {
      const result = await signInWithPopup(auth, provider);
      console.log(result.user);
      
      const userInfo = {
        token: result.user?.accessToken,
        refreshToken: result.user?.refreshToken,
        userName: result.user?.displayName,
        userEmail: result.user?.email,
        userImg: result.user?.photoURL,
      };
      secureLocalStorage.setItem("userInfo", userInfo);
      console.log("[Login] Google sign-in successful:", userInfo);
      window.location = "/home";
    } catch (error) {
      // Log error with context
      console.error("[Login] Error signing in with Google:", error);
      message.error("Google sign-in failed. Please try again.");
    }
  };

  /**
   * Handles email/password sign-in.
   * Validates input and logs events.
   */
  const handleSignInWithEmailandPassword = async () => {
    if (!validateInput(username) || !validateInput(password)) {
      message.error("Invalid username or password format.");
      return;
    }
    try {
      const result = await signInWithEmailAndPassword(auth, username, password);
      const userInfo = {
        token: result.user?.accessToken,
        refreshToken: result.user?.refreshToken,
        userName: result.user?.displayName,
        userEmail: result.user?.email,
        userImg: result.user?.photoURL,
      };
      secureLocalStorage.setItem("userInfo", userInfo);
      console.log("[Login] Email/password sign-in successful:", userInfo);
      window.location = "/home";
    } catch (error) {
      // Log error with context
      const errorCode = error.code;
      const errorMessage = error.message;
      console.error(`[Login] Sign In Error: ${errorCode} - ${errorMessage}`);
      message.error("Sign in failed. Please check your credentials.");
    }
  };

  return (
    // Main login container with two columns (one empty for design)
    <div className="flex flex-row items-center justify-evenly h-screen w-full gap-5 login fixed overflow-hidden">
      <div className="w-1/2"></div>
      <div className="flex flex-col items-center justify-center gap-5 bg-white text-black p-20 rounded-2xl text-center">
        <h1 className="text-2xl font-semibold">
          Pathmentor - The Mavericks Coding Platform
        </h1>
        <h2 className="text-lg">AI Coding Mentor | Career Planner</h2>

        {/* Username/email input with validation */}
        <Input
          value={username}
          onChange={(e) => setusername(e.target.value)}
          placeholder="Enter your username or email"
          maxLength={100}
          size="large"
        />

        {/* Password input with validation */}
        <Input.Password
          value={password}
          onChange={(e) => setpassword(e.target.value)}
          placeholder="Enter your password"
          maxLength={100}
          size="large"
        />

        {/* Login button with event handler */}
        <Button
          onClick={handleLogin}
          className={`btn w-full bg-white`}
          disabled={loginDisabled}
          size="large"
          loading={loading}
        >
          Login
        </Button>

        <div className="flex flex-row w-full items-center justify-center gap-3">
          <hr className="w-1/2 text-gray-300" />
          <span className="text-sm">OR</span>
          <hr className="w-1/2 text-gray-300" />
        </div>

        {/* Google sign-in button with event handler */}
        <Button
          size="large"
          onClick={handleGoogleSignIn}
          className={`w-full bg-white`}
        >
          <img src={googleIcon} className="size-6" alt="" /> &nbsp; Login with
          Google
        </Button>

        <p className="text-[15px] mt-2">
          If you haven't signed up yet, please{" "}
          <Link to="/signup" className="text-blue-600 font-semibold">
            sign up!
          </Link>
        </p>
      </div>
    </div>
  );
};

export default Login;
