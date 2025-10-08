import React, { useEffect, useState } from 'react';
import axios from 'axios';

function InventoryList() {
  const [items, setItems] = useState([]);

  useEffect(() => {
    axios.get('http://localhost:5000/api/items')
      .then(response => setItems(response.data))
      .catch(error => console.error(error));
  }, []);

  return (
    <div>
      <h2>Inventory</h2>
      <ul>
        {items.map(item => (
          <li key={item.id}>
            {item.name} (Qty: {item.qty})
          </li>
        ))}
      </ul>
    </div>
  );
}

export default InventoryList;
