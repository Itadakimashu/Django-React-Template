import { createBrowserRouter } from "react-router";
import MainLayout from "../layouts/mainlayout";
import HomePage from "../pages/Homepage";

const router = createBrowserRouter([
  {
    path: "/",
    element: <MainLayout />,
    children: [
      {
        index: true,
        element: <HomePage />,
      },
    ],
  },
]);

export default router;
