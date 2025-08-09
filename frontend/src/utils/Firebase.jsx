import { initializeApp } from "firebase/app";
import { getFirestore } from "firebase/firestore";
import {
  getAuth,
  GoogleAuthProvider,
  signInWithPopup,
  signOut,
} from "firebase/auth";

// Firebase config is now loaded from environment variables for security
const firebaseConfig = {
  apiKey: import.meta.env.VITE_FIREBASE_API_KEY,
  authDomain: import.meta.env.VITE_FIREBASE_AUTH_DOMAIN,
  projectId: import.meta.env.VITE_FIREBASE_PROJECT_ID,
  storageBucket: import.meta.env.VITE_FIREBASE_STORAGE_BUCKET,
  messagingSenderId: import.meta.env.VITE_FIREBASE_MESSAGING_SENDER_ID,
  appId: import.meta.env.VITE_FIREBASE_APP_ID,
  measurementId: import.meta.env.VITE_FIREBASE_MEASUREMENT_ID,
};

/**
 * Initializes Firebase app and exports authentication, provider, and database utilities.
 * @module Firebase
 */
// Initialize Firebase app
const app = initializeApp(firebaseConfig);
// Firebase authentication instance
const auth = getAuth(app);
// Google authentication provider
const provider = new GoogleAuthProvider();
// Firebase analytics instance
// Firestore database instance
const db = getFirestore(app);

// Export commonly used Firebase utilities
export { auth, provider, signInWithPopup, signOut, db };
