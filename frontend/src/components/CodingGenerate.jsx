import { Button, Input, message, Modal, Select } from "antd";
import axios from "axios";
import React, { useEffect, useState } from "react";
import {
  evaluateCodingSolutions,
  generateCodingQuestions,
} from "../utils/ApiUrls";
import secureLocalStorage from "react-secure-storage";
import Editor from "@monaco-editor/react";
import Markdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { motion } from "framer-motion";

import rehypeRaw from "rehype-raw";

const CodingGenerate = () => {
  const [topic, settopic] = useState("");
  const [difficulty, setdifficulty] = useState("easy");
  const [loading, setloading] = useState(false);
  const [code, setcode] = useState("");
  const [language, setlanguage] = useState("python");
  const [openModal, setopenModal] = useState(false);
  const [theme, settheme] = useState("light");
  const generatedQuestion = JSON.parse(localStorage.getItem("question"));
  const userInfo = secureLocalStorage.getItem("userInfo");

  const handleSubmit = async () => {
    setloading(true);

    try {
      const response = await axios.post(evaluateCodingSolutions, {
        question_id: generatedQuestion.question_id,
        user_code: code,
        username: userInfo.username ?? "admin123",
      });
      message.open({
        content: "Your code is submitted successfully!",
        key: "key",
        type: "success",
      });
      localStorage.removeItem("question");
    } catch (error) {
      message.open({
        content: "Something went wrong. Please try again later!",
        key: "key",
        type: "error",
      });
    } finally {
      setloading(false);
      setopenModal(false);
    }
  };

  const handleGenerate = async () => {
    setloading(true);

    if (generatedQuestion) return;

    try {
      const response = await axios.post(generateCodingQuestions, {
        topic: topic,
        difficulty: difficulty,
      });
      console.log(response.data);
      setopenModal(true);
      localStorage.setItem("question", JSON.stringify(response.data));
    } catch (error) {
    } finally {
      setloading(false);
    }
  };

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
      transition={{ duration: 0.8, ease: "easeInOut" }}
      className="flex flex-col items-center justify-center gap-5 m-10 mx-20 text-base"
    >
      <div className="bg-white flex flex-col shadow-lg w-3/4 p-10">
        <div>
          <label htmlFor="">Topic: &nbsp;</label>
          <Input
            size="large"
            className=""
            type="text"
            placeholder="Arrays, Strings, Linked Lists, Objects,..."
          />
        </div>

        <br />

        <div>
          <label htmlFor="">Difficulty Level: &nbsp;</label>
          <Select
            size="large"
            options={[
              { value: "easy", label: <span>Easy</span> },
              { value: "medium", label: <span>Medium</span> },
              { value: "hard", label: <span>Hard</span> },
            ]}
            onChange={(option) => setdifficulty(option)}
            value={difficulty}
            className="w-full"
          />
        </div>

        <div className="flex items-center gap-3 justify-center">
          {generatedQuestion && (
            <Button
              size="large"
              className="flex place-content-center place-self-center mt-10"
              danger
              onClick={() => setopenModal(true)}
            >
              Resume Solving Previous Question
            </Button>
          )}
          <Button
            size="large"
            className="flex place-content-center place-self-center mt-10"
            type="primary"
            onClick={handleGenerate}
            loading={loading}
          >
            Generate New Coding Question
          </Button>
        </div>
      </div>

      {openModal && (
        <Modal
          width="90vw"
          height="85vh"
          open={openModal}
          centered
          closable={false}
          footer={null}
        >
          <label htmlFor="" className="text-base font-semibold">
            Programming Language: &nbsp;
          </label>
          <Select
            options={[
              { value: "c", label: <span>C</span> },
              { value: "cpp", label: <span>C++</span> },
              { value: "python", label: <span>Python</span> },
              { value: "java", label: <span>Java</span> },
              { value: "javascript", label: <span>JavaScript</span> },
              { value: "typescript", label: <span>TypeScript</span> },
            ]}
            onChange={(option) => setlanguage(option)}
            value={language}
            className="w-1/4 flex"
          />

          <label htmlFor="" className="text-base font-semibold pl-5">
            Theme: &nbsp;
          </label>
          <Select
            onChange={(option) => settheme(option)}
            options={[
              { value: "light", label: <span>Light</span> },
              { value: "vs-dark", label: <span>Dark</span> },
            ]}
            value={theme}
          />
          <br />
          <br />
          <div className="flex items-start justify-center gap-5 overflow-scroll h-[70vh]">
            <div className="w-1/2 overflow-auto h-full border-r-2 border-gray-300">
              <Markdown
                components={{
                  table({ children }) {
                    return (
                      <table className="markdown-table my-5">{children}</table>
                    );
                  },
                  h1({ children }) {
                    return (
                      <h1 className="text-2xl my-2 font-bold">{children}</h1>
                    );
                  },
                  h2({ children }) {
                    return (
                      <h2 className="text-lg text-blue-500 my-2 font-[500]">
                        {children}
                      </h2>
                    );
                  },
                  h3({ children }) {
                    return <h3 className="my-2 font-[500]">{children}</h3>;
                  },
                  h4({ children }) {
                    return (
                      <h4 className="text-[15px] my-2 font-[500]">
                        {children}
                      </h4>
                    );
                  },
                  ul({ children }) {
                    return <ul className="list-disc ml-5 my-1">{children}</ul>;
                  },
                  ol({ children }) {
                    return (
                      <ol className="list-decimal ml-5 my-1">{children}</ol>
                    );
                  },
                  li({ children }) {
                    return <li className="ml-5 my-1">{children}</li>;
                  },
                  p({ children }) {
                    return (
                      <p className="leading-relaxed my-0.5 text-base">
                        {children}
                      </p>
                    );
                  },
                  span({ children }) {
                    return (
                      <span className="text-blue-500  cursor-pointer font-[500] pl-[2px]">
                        {children}
                      </span>
                    );
                  },
                  blockquote({ children }) {
                    return (
                      <blockquote className="border-l-4 my-2 border-gray-300 pl-5 italic">
                        {children}
                      </blockquote>
                    );
                  },
                  hr() {
                    return <hr className="my-4 border-t-2 border-gray-300" />;
                  },
                }}
                remarkPlugins={[remarkGfm]}
                rehypePlugins={[rehypeRaw]}
                children={generatedQuestion?.question}
              />
            </div>
            <Editor
              width={"50%"}
              value={code}
              onChange={(value) => setcode(value)}
              theme={theme}
              language={language}
              options={{
                minimap: { enabled: false },
                fontSize: 18,
                automaticLayout: true,
                wordWrap: "on",
              }}
            />
          </div>
          <div className="flex items-center justify-end gap-5 mt-5 text-base">
            <Button
              onClick={() => {
                setopenModal(false);
              }}
              danger
              type="primary"
            >
              Close
            </Button>
            <Button loading={loading} onClick={handleSubmit} type="primary">
              Submit
            </Button>
          </div>
        </Modal>
      )}
    </motion.div>
  );
};

export default CodingGenerate;
