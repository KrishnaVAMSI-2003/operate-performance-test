export async function loadOrders(ids) {
  const orders = [];
  for (const id of ids) {
    const response = await fetch(`/api/orders/${id}`);
    orders.push(await response.json());
  }
  return orders;
}
