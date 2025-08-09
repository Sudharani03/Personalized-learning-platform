import { Input } from "antd";
import axios from "axios";
import React, { useEffect, useRef, useState } from "react";
import { useNavigate } from "react-router-dom";
import { headers, OPENAI_URL } from "../utils/Config";
import ai from "../assets/ai.png";
import newchat from "../assets/newchat.jpg";
import user from "../assets/user.png";
import { Button } from "antd";
import { RiMailSendFill, RiChatNewLine } from "react-icons/ri";
import Groq from "groq-sdk";
import remarkGfm from "remark-gfm";
import rehypeRaw from "rehype-raw";
import Markdown from "react-markdown";
import { motion } from "framer-motion";

// Dummy message shown while waiting for AI response
const DUMMY_AI_MESSAGE = {
  role: "assistant",
  content: "Coding Assistant is generating the response...",
};
// System prompt for the AI model
const SYSTEM_PROMPT = "You are a helpful assistant.";

/**
 * Chat component for user-AI conversation.
 * Handles message state, sending, and rendering chat UI.
 * @component
 */
const Chat = () => {
  const navigate = useNavigate();
  const [messages, setmessages] = useState([]);
  const [userInput, setuserInput] = useState("");
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const groq = new Groq({
    apiKey: import.meta.env.VITE_REACT_APP_GROQ_API_KEY,
    dangerouslyAllowBrowser: true,
  });

  /**
   * Removes the dummy AI message if present at the end of the messages array.
   * @param {Array} prev - Previous messages array.
   * @returns {Array} Updated messages array.
   */
  const removeDummyMessage = (prev) => {
    const last = prev[prev.length - 1];
    return last &&
      last.role === "assistant" &&
      last.content === DUMMY_AI_MESSAGE.content
      ? prev.slice(0, -1)
      : prev;
  };

  /**
   * Starts a new chat by clearing messages and input.
   */
  const handleNewChat = () => {
    setmessages([]);
    setuserInput("");
    setLoading(false);
  };

  /**
   * Sends the user's message to the AI and updates the chat state.
   */
  const handleSendMessage = async () => {
    if (!userInput.trim()) return;
    const userMessage = { role: "user", content: userInput };
    setmessages((prev) => [...prev, userMessage, DUMMY_AI_MESSAGE]);
    setuserInput("");
    setLoading(true);

    try {
      const chatCompletion = await axios.post(
        OPENAI_URL,
        {
          model: "gpt-4o",
          messages: [
            { role: "system", content: SYSTEM_PROMPT },
            ...[...messages, userMessage].map((msg) => ({
              role: msg.role,
              content: msg.content,
            })),
            {
              role: "user",
              content:
                "Please respond to the user's message and advise them on how to improve their coding skills and career growth based on the role. for a general greeting message, use shorter response.",
            },
          ],
        },
        headers
      );

      const assistantReply =
        chatCompletion.data.choices?.[0]?.message?.content ||
        "No response from assistant.";
      setmessages((prev) => [
        ...removeDummyMessage(prev),
        { role: "assistant", content: assistantReply },
      ]);
    } catch (error) {
      console.log(error);

      setmessages((prev) => [
        ...removeDummyMessage(prev),
        {
          role: "assistant",
          content: "Sorry, there was an error processing your request.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  // Scroll to bottom when messages change
  useEffect(() => {
    if (messagesEndRef.current) {
      messagesEndRef.current.scrollIntoView({ behavior: "smooth" });
    }
  }, [messages]);

  return (
    // Main chat container with message list and input area
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
      transition={{ duration: 0.8, ease: "easeInOut" }}
      className="flex flex-col h-full px-10 pt-5 m-10"
    >
      <div className="flex-1 overflow-x-hidden overflow-y-auto p-5 pb-2">
        <div
          className={`flex flex-col items-center justify-center ${
            messages.length === 0 ? "h-full w-full" : ""
          }`}
        >
          {/* Render chat messages or welcome image if no messages */}
          {messages.length > 0 ? (
            messages.map((msg, index) => {
              const isUser = msg.role === "user";
              const isAssistant = msg.role === "assistant";
              const isDummy =
                isAssistant && msg.content === DUMMY_AI_MESSAGE.content;
              return isUser ? (
                <div
                  className="flex place-self-end gap-1 items-start max-w-[80%] mb-5"
                  key={index}
                >
                  <div className="border border-[#41C5F2] p-2 px-4 rounded-l-xl rounded-br-xl w-full break-words mb-2 text-[15px] bg-white shadow-lg">
                    {msg.content}
                  </div>
                  <img src={user} alt="user" className="w-10 h-10 -mt-4" />
                </div>
              ) : (
                isAssistant && (
                  <div
                    className="flex place-self-start gap-1 items-start mb-5 max-w-[80%]"
                    key={index}
                  >
                    <img src={ai} alt="ai" className="w-9 h-10 -mt-4" />
                    <div
                      className={
                        isDummy
                          ? "font-semibold animate-fade w-full break-words bg-transparent px-4 text-[15px]"
                          : "border border-[#41C5F2] p-2 px-4 rounded-r-xl rounded-bl-xl w-full break-words text-[15px] bg-white shadow-lg"
                      }
                    >
                      <Markdown
                        components={{
                          table({ children }) {
                            return (
                              <table className="markdown-table my-5">
                                {children}
                              </table>
                            );
                          },
                          h1({ children }) {
                            return (
                              <h1 className="text-2xl my-2 font-bold">
                                {children}
                              </h1>
                            );
                          },
                          h2({ children }) {
                            return (
                              <h2 className="text-xl my-2 font-[500]">
                                {children}
                              </h2>
                            );
                          },
                          h3({ children }) {
                            return (
                              <h3 className="text-lg my-2 font-[500]">
                                {children}
                              </h3>
                            );
                          },
                          h4({ children }) {
                            return (
                              <h4 className="text-[15px] my-2 font-[500]">
                                {children}
                              </h4>
                            );
                          },
                          ul({ children }) {
                            return (
                              <ul className="list-disc ml-5 my-1">
                                {children}
                              </ul>
                            );
                          },
                          ol({ children }) {
                            return (
                              <ol className="list-decimal ml-5 my-1">
                                {children}
                              </ol>
                            );
                          },
                          li({ children }) {
                            return <li className="ml-5 my-1">{children}</li>;
                          },
                          p({ children }) {
                            return (
                              <p className="leading-relaxed my-0.5">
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
                            return (
                              <hr className="my-4 border-t-2 border-gray-300" />
                            );
                          },
                        }}
                        remarkPlugins={[remarkGfm]}
                        rehypePlugins={[rehypeRaw]}
                        children={msg.content}
                      />
                    </div>
                  </div>
                )
              );
            })
          ) : (
            <div className="m-auto flex flex-col items-center justify-center gap-5">
              <img
                className="w-full sm:w-[60%] md:w-[55%] lg:w-[50%] rounded-xl drop-shadow-xl"
                src={newchat}
                alt=""
              />
              <p className="text-base text-center">
                Start your conversation with Coding Assistant by sending a
                message!!
              </p>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>
      </div>
      {/* Input area for new message and new chat button */}
      <div className="w-full flex gap-6 px-2 sticky bottom-0">
        <Button
          onClick={handleNewChat}
          title={messages.length === 0 ? "Already in a new chat" : "New Chat"}
          disabled={messages.length === 0}
          size="large"
          className="w-fit"
        >
          <RiChatNewLine className="flex size-5 cursor-pointer" /> New Chat
        </Button>
        <Input
          onPressEnter={handleSendMessage}
          size="large"
          value={userInput}
          placeholder={
            loading ? "Please wait..." : "Please enter your message..."
          }
          onChange={(e) => setuserInput(e.target.value)}
          disabled={loading}
        />
        <Button
          size="large"
          title={userInput ? "Send message" : "Please enter your message"}
          type={userInput ? "primary" : undefined}
          onClick={handleSendMessage}
          disabled={!userInput}
        >
          <RiMailSendFill className="size-5" />
        </Button>
      </div>
    </motion.div>
  );
};

export default Chat;
