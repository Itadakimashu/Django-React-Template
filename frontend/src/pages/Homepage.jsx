import { useEffect, useState } from "react";

const HomePage = () => {
  const [user, setUser] = useState("");
  useEffect(() => {
    fetchData();
  }, []);
  const fetchData = async () => {
    try {
      const response = await fetch('/api/user');
      const data = await response.json();
      console.log(data);
      setUser(data);
    }
    catch (error) {
      console.error('Error fetching data:', error);
    }
  };
  return (
    <div>
      <h1>Welcome to the Home Page</h1>
      <p>This is the main content of the homepage.</p>
    </div>
  );
};

export default HomePage;
