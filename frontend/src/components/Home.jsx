import { useEffect, useState, useRef } from "react";
import axios from "axios";
import React from "react";
import { PiSparkleBold } from "react-icons/pi";
import secureLocalStorage from "react-secure-storage";
import { IoIosArrowDropdownCircle } from "react-icons/io";
import { IoIosArrowDropupCircle } from "react-icons/io";
import { headers, OPENAI_URL, Roadmap_System_Prompt } from "../utils/Config";
import { db } from "../utils/Firebase";
import { collection, addDoc } from "firebase/firestore";
import { Button, Input, Select } from "antd";
import { AiOutlineLoading3Quarters } from "react-icons/ai";
import { useNavigate } from "react-router-dom";
import RoadmapTimeline from "./RoadmapTimeline";
import competeCoding from "../assets/compete-coding.avif";
import practiceCoding from "../assets/practice-coding.avif";
import buildProject from "../assets/build-project.avif";
import codeTest from "../assets/code-test.avif";
import aiTutor from "../assets/ai-tutor-robo.png";
import { motion } from "framer-motion";

const Home = () => {
  const navigate = useNavigate();

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
      transition={{ duration: 0.8, ease: "easeInOut" }}
      className="rounded-lg flex flex-col items-center  bg-white overflow-scroll m-10 mx-20"
    >
      <div className="w-full overflow-scroll text-center pt-10">
        <h2 className="text-xl font-semibold mt-5">
          Master Programming with Pathmentor
        </h2>
        <h1 className="text-3xl font-semibold text-red-400 my-5">
          Bored of Theory? Let’s Code for Real
        </h1>
        <p className="text-4xl mt-10">
          <span className="bg-gradient-to-r font-semibold pr-1 text-blue-500 bg-clip-text">
            Pathmentor - The Mavericks Coding Platform
          </span>
        </p>
        <div className="">
          <div className="flex items-center justify-center gap-20 w-full my-10 mt-20">
            <img
              className="flex place-self-start w-[400px] h-[400px] rounded-xl"
              src={competeCoding}
              alt=""
            />
            <div className="text-left w-1/3">
              <p className="text-lg font-semibold text-yellow-600">
                Coding Contests
              </p>
              <p className="text-xl">
                Show off what you’ve got and learn from top coders worldwide.
              </p>
            </div>
          </div>
          <div className="flex items-center justify-center gap-20 w-full my-10 mt-20">
            <div className="text-right w-1/3">
              <p className="text-lg font-semibold text-yellow-600">
                Real World Projects
              </p>
              <p className="text-xl">
                Work on hands-on projects that reflect real industry challenges
              </p>
            </div>
            <img
              className="flex place-self-end w-[400px] h-[400px] rounded-xl"
              src={buildProject}
              alt=""
            />
          </div>
          <div className="flex items-center justify-center gap-20 w-full my-10 mt-20">
            <img
              className="flex place-self-start w-[400px] h-[400px] rounded-xl"
              src={practiceCoding}
              alt=""
            />

            <div className="text-left w-1/3">
              <p className="text-lg font-semibold text-yellow-600">
                Real World Problems
              </p>
              <p className="text-xl">Practice to Solve Real World Problems </p>
            </div>
          </div>
          <div className="flex items-center justify-center gap-20 w-full my-10 mt-20">
            <div className="text-right w-1/3">
              <p className="text-lg font-semibold text-yellow-600">AI Mentor</p>
              <p className="text-xl">
                Your Personal AI Tutor : Solve Problems Instantly
              </p>
            </div>
            <img
              className="flex place-self-end w-[400px] h-[400px] rounded-xl"
              src={aiTutor}
              alt=""
            />
          </div>

          <div className="flex items-center justify-center gap-20 w-full my-10 mt-20">
            <img
              className="flex place-self-start w-[400px] h-[400px] rounded-xl"
              src={codeTest}
              alt=""
            />
            <div className="text-left w-1/3">
              <p className="text-lg font-semibold text-yellow-600">
                Online Compiler
              </p>
              <p className="text-xl">Your Interactive Coding Playground</p>
            </div>
          </div>
        </div>
      </div>
    </motion.div>
  );
};

export default Home;
