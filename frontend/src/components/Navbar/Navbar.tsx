import React from 'react';
import Link from 'next/link';
import styles from './Navbar.module.css';

const Navbar: React.FC = () => {
  return (
    <nav className={styles.navbar}>
      <ul className={styles.navList}>
        <li>
          <Link href="/" className={styles.navLink}>
            Home
          </Link>
        </li>
        <li>
          <Link href="/restaurants" className={styles.navLink}>
            Restaurants
          </Link>
        </li>
        <li>
          <Link href="/profile" className={styles.navLink}>
            Login/Profile
          </Link>
        </li>
        <li>
          <Link href="/cart" className={styles.navLink}>
            Cart
          </Link>
        </li>
        {/* Add more links as needed, e.g., for admin or specific user states */}
      </ul>
    </nav>
  );
};

export default Navbar;
