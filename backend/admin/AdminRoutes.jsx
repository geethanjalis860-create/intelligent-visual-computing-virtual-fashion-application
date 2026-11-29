import { Routes, Route } from "react-router-dom";
import AdminDashboard from "./AdminDashboard/AdminDashboard";

// One route renders the whole console. Sidebar clicks switch sections inside
// AdminDashboard (URL hash, e.g. /admin#orders), and old links such as
// /admin/products or /admin/orders still open the right section.
function AdminRoutes() {
  return (
    <Routes>
      <Route path="/*" element={<AdminDashboard />} />
    </Routes>
  );
}

export default AdminRoutes;