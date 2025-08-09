import React, { useState } from "react";
import { Layout as AntLayout, ConfigProvider, theme } from "antd";
import Header from "./Header";
import Sidebar from "./Sidebar";
import { PathmentorContext } from "../utils/Context";
import secureLocalStorage from "react-secure-storage";

const { Sider, Content } = AntLayout;

// Layout component wraps the main app structure with header, sidebar, and content
const Layout = ({ children }) => {
  const userInfo = secureLocalStorage.getItem("userInfo");
  const [collapsed, setCollapsed] = useState(false);
  const { appTheme, setAppTheme } = PathmentorContext();
  return (
    <ConfigProvider>
      <AntLayout className="min-h-screen overflow-auto text-base w-full fixed">
        {userInfo && (
          <Sider
            width={"20%"}
            trigger={null}
            collapsible
            collapsed={collapsed}
            className="h-screen shadow"
          >
            <Sidebar collapsed={collapsed} />
          </Sider>
        )}
        <AntLayout className="flex">
          {userInfo && (
            <Header setCollapsed={setCollapsed} collapsed={collapsed} />
          )}

          <Content className="h-[80vh] overflow-y-scroll">{children}</Content>
        </AntLayout>
      </AntLayout>
    </ConfigProvider>
  );
};

export default Layout;
