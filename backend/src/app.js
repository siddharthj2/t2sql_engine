const express = require('express');
const cors = require('cors');
require('dotenv').config();

const app = express();
const port = process.env.PORT || 3001;

const chatRoutes = require('./routes/chat.route');

app.use(cors());
app.use(express.json());

app.use('/api/chat', chatRoutes);

app.get('/', (req, res) => {
    res.send('Backend API is running');
});

app.listen(port, () => {
    console.log(`Backend server running on port ${port}`);
});
