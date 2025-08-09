import React, { useEffect, useState } from "react";
import { trackPerformance } from "../utils/ApiUrls";
import axios from "axios";
import secureLocalStorage from "react-secure-storage";
import { db } from "../utils/Firebase";
import { Avatar, Button, message, Modal, Table } from "antd";
import { IoEyeOutline } from "react-icons/io5";
import { AiOutlineEye } from "react-icons/ai";
import { MdOutlineDelete } from "react-icons/md";
import { setDoc } from "firebase/firestore";
import moment from "moment";
import { motion } from "framer-motion";

const TrackProgress = () => {
  const [loading, setloading] = useState(false);
  const userName = secureLocalStorage.getItem("userInfo").username;
  const [data, setdata] = useState([]);
  const [pagination, setPagination] = useState({ current: 1, pageSize: 5 });

  const handleGenerate = async () => {
    setloading(true);

    try {
      const response = await axios.get(
        trackPerformance + (userName ?? "admin123")
      );
      setdata(response.data.history);
    } catch (error) {
    } finally {
      setloading(false);
    }
  };

  useEffect(() => {
    handleGenerate();
  }, []);

  const columns = [
    {
      title: "S. No",
      dataIndex: "id",
      key: "id",
      render: (text, record, index) => (
        <span>
          {index + 1 + (pagination.current - 1) * pagination.pageSize}
        </span>
      ),
    },
    {
      title: "Coding Practice ID",
      dataIndex: "hackathon_id",
      key: "hackathon_id",
      // render: (text) =>
      //   text ? text.charAt(0).toUpperCase() + text.slice(1).toLowerCase() : "",
      // sorter: (a, b) => (a.role || "").localeCompare(b.role || ""),
    },
    {
      title: "Result",
      dataIndex: "hackathon_result",
      key: "hackathon_result",
      render: (text) =>
        text ? text.charAt(0).toUpperCase() + text.slice(1).toLowerCase() : "",
      sorter: (a, b) => (a.complexity || "").localeCompare(b.complexity || ""),
    },
    // {
    //   title: "No of Phases",
    //   dataIndex: "numberofPhases",
    //   key: "numberofPhases",
    //   render: (text, record) => <span>{text + " phases"}</span>,
    // },
    // {
    //   title: "Duration in Months",
    //   dataIndex: "durationInMonths",
    //   key: "durationInMonths",
    //   render: (text, record) => <span>{text + " months"}</span>,
    // },
    {
      title: "Created At",
      dataIndex: "timestamp",
      key: "timestamp",
      render: (text) => {
        const date = text?.toDate ? text.toDate() : text;
        return <span>{moment(date).format("DD-MM-YYYY, hh:mm:ss a")}</span>;
      },
      sorter: (a, b) => {
        const dateA = a.createdAt?.toDate
          ? a.createdAt.toDate()
          : new Date(a.createdAt);
        const dateB = b.createdAt?.toDate
          ? b.createdAt.toDate()
          : new Date(b.createdAt);
        return dateA - dateB;
      },
    },
    {
      title: "Action",
      dataIndex: "action",
      key: "action",
      render: (text, record) => (
        <div
          className="flex items-center gap-4"
          onClick={() =>
            setcurrentRoadmap(data.filter((roadmap) => roadmap.id == record.id))
          }
        >
          {/* View Roadmap icon */}
          <AiOutlineEye
            onClick={() => setviewModal(true)}
            title="View Roadmap"
            className="text-3xl border border-blue-500 text-blue-500 p-1 rounded cursor-pointer hover:opacity-70"
          />
          {/* Delete Roadmap icon */}
          <MdOutlineDelete
            onClick={() => setdeleteModal(true)}
            title="Delete Roadmap"
            className="text-3xl border p-1 rounded border-red-500 text-red-500 cursor-pointer hover:opacity-70"
          />
        </div>
      ),
    },
  ];

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
      transition={{ duration: 0.8, ease: "easeInOut" }}
      className="bg-white flex flex-col mx-20 shadow-lg m-10"
    >
      <Table
        className="overflow-scroll p-10"
        dataSource={data}
        columns={columns}
        loading={loading}
        pagination={{
          position: ["bottomCenter"],
          current: pagination.current,
          pageSize: pagination.pageSize,
          // total: data?.length || 0,
          pageSizeOptions: [5, 10, 20],
          onChange: (page, pageSize) =>
            setPagination({ current: page, pageSize }),
          showSizeChanger: true,
        }}
      />
    </motion.div>
  );
};

export default TrackProgress;
