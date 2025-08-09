import React from "react";
import { RiChatSmileAiFill } from "react-icons/ri";
import { RiRoadMapFill } from "react-icons/ri";
import { GoHomeFill } from "react-icons/go";
import { Menu } from "antd";
import { useNavigate, useLocation } from "react-router-dom";
import { MdQuiz } from "react-icons/md";
import { FaCode } from "react-icons/fa6";
import logo from "../assets/plain-logo.png";
import { RiProfileFill } from "react-icons/ri";
import { GiProgression } from "react-icons/gi";

// Sidebar component for navigation links
const Sidebar = ({ collapsed }) => {
  const navigate = useNavigate();
  const location = useLocation();

  // Mapping of routes to menu keys
  const paths = {
    "/home": "1",
    "/chat-with-ai": "2",
    "/generate-quiz": "3",
    "/generate-coding-questions": "4",
    "/generate-roadmap": "5",
    "/my-roadmaps": "6",
    "/track-progress": "7",
  };
  const selectedKey = paths[location.pathname] || "1";

  // Sidebar menu items
  const sidebarItems = [
    {
      key: "1",
      icon: <GoHomeFill />, // Home icon
      label: "Home",
    },
    {
      key: "2",
      icon: <RiChatSmileAiFill />, // Chat icon
      label: "Chat with AI",
    },
    // {
    //   key: "3",
    //   icon: <MdQuiz />, // Chat icon
    //   label: "Generate Quiz",
    // },
    {
      key: "4",
      icon: <FaCode />, // Chat icon
      label: "Practice Coding",
    },
    {
      key: "7",
      icon: <GiProgression />, // Roadmap icon
      label: "Track Progress",
    },
    {
      key: "5",
      icon: <RiRoadMapFill />, // Roadmap icon
      label: "Personalized Learning",
    },
    {
      key: "6",
      icon: <RiProfileFill />, // Roadmap icon
      label: "My Roadmaps",
    },
  ];

  // Handles menu item click and navigation
  const handleMenuClick = (e) => {
    if (e.key === "1") navigate("/home");
    else if (e.key === "2") navigate("/chat-with-ai");
    else if (e.key === "3") navigate("/generate-quiz");
    else if (e.key === "4") navigate("/generate-coding-questions");
    else if (e.key === "5") navigate("/generate-roadmap");
    else if (e.key === "6") navigate("/my-roadmaps");
    else if (e.key === "7") navigate("/track-progress");
  };

  return (
    <div>
      <div className="flex items-center justify-center gap-3 cursor-pointer">
        <img
          src={logo}
          className="w-12 cursor-pointer flex place-self-center py-5"
          alt=""
        />
        {!collapsed && (
          <p className="text-white font-semibold text-xl font-serif">
            Pathmentor
          </p>
        )}
      </div>
      <Menu
        mode="inline"
        selectedKeys={[selectedKey]}
        style={{ height: "100%" }}
        items={sidebarItems}
        onClick={handleMenuClick}
        theme="dark"
      />
    </div>
  );
};

export default Sidebar;
