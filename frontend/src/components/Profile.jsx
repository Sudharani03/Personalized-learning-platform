import React from "react";
// Importing React for JSX support
import { Card } from "antd";
import secureLocalStorage from "react-secure-storage";
import { motion } from "framer-motion";

// Importing secureLocalStorage for potential user info (not currently used in rendering)

// Profile data object containing all the static profile information
const profile = {
  firstName: "Sandeep",
  lastName: "Gr",
  dateOfBirth: "23-03-2001",
  address: "Chennai, Tamilnadu, India",
  phoneNumber: "+918754225785",
  personalEmail: "grsandeep87@gmail.com",
  professionalEmail: "2000080669@hexaware.com",
  currentRole: "React Frontend Developer",
  experience: "3 years at Hexaware Technologies Ltd",
  education: "B.E. Computer Science and Engineering",
  linkedin: "https://www.linkedin.com/in/gr-sandeep",
  github: "https://www.github.com/gr-sandeep",
  skills:
    "ReactJS, JavaScript, HTML, CSS, Tailwind, Ant Design, Material UI, Redux",
};

// Optionally fetch user info from secure local storage (not used in rendering)
const userInfo = secureLocalStorage.getItem("userInfo");

// Profile component displays the user's profile in a styled two-column layout using Tailwind CSS
const Profile = () => (
  // Main container with padding, margin, rounded corners, shadow, and max width
  <motion.div
    initial={{ opacity: 0 }}
    animate={{ opacity: 1 }}
    exit={{ opacity: 0 }}
    transition={{ duration: 0.8, ease: "easeInOut" }}
    className="p-10 m-10 mx-20  rounded-lg shadow-lg max-w-4xl text-base bg-white"
  >
    {/* Profile title */}
    <h2 className="text-2xl font-bold mb-8 text-center text-gray-800">
      My Profile
    </h2>
    {/* Grid layout for profile details: single column on mobile, two columns on medium+ screens */}
    <div className="grid grid-cols-1 md:grid-cols-2 gap-x-12 gap-y-6">
      {/* First Name */}
      <div>
        <span className="font-semibold text-gray-700">First Name:</span>{" "}
        <span className="text-gray-900">{profile.firstName}</span>
      </div>
      {/* Last Name */}
      <div>
        <span className="font-semibold text-gray-700">Last Name:</span>{" "}
        <span className="text-gray-900">{profile.lastName}</span>
      </div>
      {/* Date of Birth */}
      <div>
        <span className="font-semibold text-gray-700">Date of Birth:</span>{" "}
        <span className="text-gray-900">{profile.dateOfBirth}</span>
      </div>
      {/* Address */}
      <div>
        <span className="font-semibold text-gray-700">Address:</span>{" "}
        <span className="text-gray-900">{profile.address}</span>
      </div>
      {/* Phone Number */}
      <div>
        <span className="font-semibold text-gray-700">Phone Number:</span>{" "}
        <span className="text-gray-900">{profile.phoneNumber}</span>
      </div>
      {/* Personal Email */}
      <div>
        <span className="font-semibold text-gray-700">Personal Email:</span>{" "}
        <span className="text-gray-900">{profile.personalEmail}</span>
      </div>
      {/* Professional Email */}
      <div>
        <span className="font-semibold text-gray-700">Professional Email:</span>{" "}
        <span className="text-gray-900">{profile.professionalEmail}</span>
      </div>
      {/* Current Role */}
      <div>
        <span className="font-semibold text-gray-700">Current Role:</span>{" "}
        <span className="text-gray-900">{profile.currentRole}</span>
      </div>
      {/* Experience */}
      <div>
        <span className="font-semibold text-gray-700">Experience:</span>{" "}
        <span className="text-gray-900">{profile.experience}</span>
      </div>
      {/* Education */}
      <div>
        <span className="font-semibold text-gray-700">Education:</span>{" "}
        <span className="text-gray-900">{profile.education}</span>
      </div>
      {/* LinkedIn link */}
      <div>
        <span className="font-semibold text-gray-700">LinkedIn:</span>{" "}
        <a
          href={profile.linkedin}
          target="_blank"
          rel="noopener noreferrer"
          className="text-blue-600 underline break-all"
        >
          {profile.linkedin}
        </a>
      </div>
      {/* GitHub link */}
      <div>
        <span className="font-semibold text-gray-700">GitHub:</span>{" "}
        <a
          href={profile.github}
          target="_blank"
          rel="noopener noreferrer"
          className="text-blue-600 underline break-all"
        >
          {profile.github}
        </a>
      </div>
      {/* Skills row spans both columns on medium+ screens */}
      <div className="md:col-span-2">
        <span className="font-semibold text-gray-700">Skills:</span>{" "}
        <span className="text-gray-900">{profile.skills}</span>
      </div>
    </div>
  </motion.div>
);

export default Profile;
// Exporting the Profile component as default
