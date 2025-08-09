import React from "react";
import { useNavigate } from "react-router";
import secureLocalStorage from "react-secure-storage";
import { auth, signOut } from "../utils/Firebase";
import { Button, Dropdown } from "antd";
import { TbLogout2 } from "react-icons/tb";
import { MdOutlineAccountCircle } from "react-icons/md";
import { MdOutlineWbSunny } from "react-icons/md";
import { LuMoon } from "react-icons/lu";
import { MenuFoldOutlined, MenuUnfoldOutlined } from "@ant-design/icons";
import { PathmentorContext } from "../utils/Context";
import user from "../assets/user.png";

// Header component for the top navigation bar
const Header = ({ setCollapsed, collapsed }) => {
  const navigate = useNavigate();
  const userInfo = secureLocalStorage.getItem("userInfo");

  const { appTheme, toggleTheme } = PathmentorContext();

  // Handles user logout and clears local storage
  const handleLogout = async () => {
    try {
      const response = await signOut(auth);
      secureLocalStorage.clear();
      document.documentElement.classList.remove("dark");
      window.location = "/";
    } catch (error) {
      console.error(error);
    }
  };

  // Dropdown menu items for user profile and logout
  const items = [
    {
      key: "1",
      label: (
        <div
          className="flex items-center gap-4 px-1"
          onClick={() => navigate("/my-profile")}
        >
          <MdOutlineAccountCircle fontSize={24} />
          <p>My Profile</p>
        </div>
      ),
    },
    {
      type: "divider",
    },
    {
      key: "3",
      label: (
        <div className="flex items-center gap-4 px-1" onClick={handleLogout}>
          <TbLogout2 fontSize={22} />
          <p>Logout</p>
        </div>
      ),
    },
  ];

  return (
    // Main header container with logo, menu button, and user dropdown
    <div className="shadow bg-white h-[9vh] flex items-center justify-between p-2 pr-3 pl-0 sticky top-0 z-50 w-full">
      <div className="flex gap-2 items-center">
        {/* Sidebar collapse/expand button */}
        <Button
          type="text"
          icon={collapsed ? <MenuUnfoldOutlined /> : <MenuFoldOutlined />}
          onClick={() => setCollapsed(!collapsed)}
          style={{
            fontSize: "20px",
            width: 64,
            height: 64,
          }}
        />
      </div>

      <div className="flex gap-6 items-center ">
        {/* User avatar dropdown menu */}
        <Dropdown menu={{ items }} trigger={["click"]}>
          {userInfo?.userImg ? (
            <img
              src={userInfo?.userImg}
              className="size-10 rounded-full cursor-pointer"
              alt=""
            />
          ) : (
            <img src={user} alt="user" className="w-10 h-10" />
          )}
        </Dropdown>
      </div>
    </div>
  );
};

export default Header;
