import { Button, Input, message } from "antd";
import axios from "axios";
import React, { useState } from "react";
import { Link, useNavigate } from "react-router";
import { signup } from "../utils/ApiUrls";

const Signup = () => {
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    username: "",
    password: "",
    confirm_password: "",
    resume_text: "",
    past_performance: "",
    skill_vector: "",
  });
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prevFormData) => ({
      ...prevFormData,
      [name]: value,
    }));
  };

  const handleSignup = async () => {
    setLoading(true);
    try {
      const response = await axios.post(signup, { ...formData });
      console.log(response);
      message.open({
        key: "key",
        content: "Signup successful!",
        type: "success",
      });
      navigate("/");
    } catch (error) {
      console.log(error);
      message.open({
        key: "key",
        content: error?.response?.data?.detail + "!" || "Signup failed!",
        type: "error",
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-row items-center justify-evenly h-screen w-full gap-5 login fixed overflow-hidden">
      <div className="w-1/2"></div>
      <div className="flex flex-col items-center justify-center gap-5 bg-white text-black p-20 rounded-2xl text-center">
        <h1 className="font-semibold text-lg text-center">
          Please fill all the fields and then signup!
        </h1>

        <div className="flex flex-col gap-5">
          <Input
            name="name"
            onChange={handleChange}
            value={formData.name}
            placeholder="Enter your name"
            size="large"
            type="text"
          />
          <Input
            name="email"
            onChange={handleChange}
            value={formData.email}
            placeholder="Enter your email id"
            size="large"
            type="email"
          />
          <Input
            name="username"
            onChange={handleChange}
            value={formData.username}
            placeholder="Enter your username"
            size="large"
            type="text"
          />
          <Input.Password
            name="password"
            onChange={handleChange}
            value={formData.password}
            placeholder="Enter your password"
            size="large"
            type="password"
          />
          <Input.Password
            name="confirm_password"
            onChange={handleChange}
            value={formData.confirm_password}
            placeholder="Re-enter your password"
            size="large"
            type="password"
          />

          <Button
            loading={loading}
            onClick={handleSignup}
            className="mt-1"
            type="primary"
            size="large"
          >
            Signup
          </Button>
        </div>
        <p>
          If you have signed up already, please
          <Link to="/" className="text-blue-600 font-semibold">
            &nbsp;log in!
          </Link>
        </p>
      </div>
    </div>
  );
};

export default Signup;
