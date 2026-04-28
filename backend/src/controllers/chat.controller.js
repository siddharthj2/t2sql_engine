const llmProxy = require('../services/llmProxy.service');

const chat = async (req, res) => {
    try {
        const { query } = req.body;
        if (!query) {
            return res.status(400).json({ error: 'Query is required' });
        }

        const result = await llmProxy.queryLLM(query);
        res.json(result);
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
};

module.exports = {
    chat,
};
