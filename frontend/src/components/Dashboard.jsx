import React, { useState, useEffect } from 'react';
import axios from 'axios';

export default function Dashboard() {
    const [subreddits, setSubreddits] = useState([]);
    const [subscribers, setSubscribers] = useState([]);
    const [history, setHistory] = useState([]);
    const [newSubreddit, setNewSubreddit] = useState('');
    const [newSubscriber, setNewSubscriber] = useState('');
    const [loading, setLoading] = useState(false);
    const [message, setMessage] = useState('');

    useEffect(() => {
        fetchData();
    }, []);

    const fetchData = async () => {
        try {
            const subsRes = await axios.get('/api/subreddits/');
            setSubreddits(subsRes.data);
            const subscRes = await axios.get('/api/subscribers/');
            setSubscribers(subscRes.data);
            const histRes = await axios.get('/api/history/');
            setHistory(histRes.data);
        } catch (error) {
            console.error("Error fetching data", error);
        }
    };

    const addSubreddit = async () => {
        if (!newSubreddit) return;
        try {
            await axios.post('/api/subreddits/', { name: newSubreddit });
            setNewSubreddit('');
            fetchData();
        } catch (error) {
            console.error("Error adding subreddit", error);
        }
    };

    const addSubscriber = async () => {
        if (!newSubscriber) return;
        try {
            await axios.post('/api/subscribers/', { email: newSubscriber });
            setNewSubscriber('');
            fetchData();
        } catch (error) {
            console.error("Error adding subscriber", error);
        }
    };

    const deleteSubreddit = async (id) => {
        if (!window.confirm("Are you sure?")) return;
        try {
            await axios.delete(`/api/subreddits/${id}`);
            fetchData();
        } catch (error) {
            console.error("Error deleting subreddit", error);
        }
    };

    const deleteSubscriber = async (id) => {
        if (!window.confirm("Are you sure?")) return;
        try {
            await axios.delete(`/api/subscribers/${id}`);
            fetchData();
        } catch (error) {
            console.error("Error deleting subscriber", error);
        }
    };

    const runWorkflow = async () => {
        setLoading(true);
        setMessage('Running workflow... this may take a minute.');
        try {
            await axios.post('/api/workflow/run');
            setMessage('Workflow completed successfully!');
            fetchData();
        } catch (error) {
            setMessage('Error running workflow.');
            console.error(error);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="space-y-6">
            {/* Actions */}
            <div className="bg-white shadow px-4 py-5 sm:rounded-lg sm:p-6">
                <div className="md:grid md:grid-cols-3 md:gap-6">
                    <div className="md:col-span-1">
                        <h3 className="text-lg font-medium leading-6 text-gray-900">Actions</h3>
                        <p className="mt-1 text-sm text-gray-500">Trigger the automation manually.</p>
                    </div>
                    <div className="mt-5 md:mt-0 md:col-span-2">
                        <button
                            onClick={runWorkflow}
                            disabled={loading}
                            className={`inline-flex justify-center py-2 px-4 border border-transparent shadow-sm text-sm font-medium rounded-md text-white ${loading ? 'bg-gray-400' : 'bg-indigo-600 hover:bg-indigo-700'}`}
                        >
                            {loading ? 'Running...' : 'Run Workflow Now'}
                        </button>
                        {message && <p className="mt-2 text-sm text-gray-600">{message}</p>}
                    </div>
                </div>
            </div>

            {/* Subreddits */}
            <div className="bg-white shadow px-4 py-5 sm:rounded-lg sm:p-6">
                <div className="md:grid md:grid-cols-3 md:gap-6">
                    <div className="md:col-span-1">
                        <h3 className="text-lg font-medium leading-6 text-gray-900">Subreddits</h3>
                        <p className="mt-1 text-sm text-gray-500">Manage subreddits to scan.</p>
                    </div>
                    <div className="mt-5 md:mt-0 md:col-span-2">
                        <div className="flex gap-2 mb-4">
                            <input
                                type="text"
                                value={newSubreddit}
                                onChange={(e) => setNewSubreddit(e.target.value)}
                                placeholder="subreddit_name"
                                className="shadow-sm focus:ring-indigo-500 focus:border-indigo-500 block w-full sm:text-sm border-gray-300 rounded-md border p-2"
                            />
                            <button onClick={addSubreddit} className="bg-green-600 text-white px-4 py-2 rounded-md hover:bg-green-700">Add</button>
                        </div>
                        <ul className="divide-y divide-gray-200">
                            {subreddits.map((sub) => (
                                <li key={sub.id} className="py-2 flex justify-between">
                                    <span>r/{sub.name}</span>
                                    <div className="flex items-center gap-4">
                                        <span className={sub.is_active ? "text-green-600" : "text-red-600"}>{sub.is_active ? "Active" : "Inactive"}</span>
                                        <button onClick={() => deleteSubreddit(sub.id)} className="text-red-600 hover:text-red-800 text-sm">Delete</button>
                                    </div>
                                </li>
                            ))}
                        </ul>
                    </div>
                </div>
            </div>

            {/* Subscribers */}
            <div className="bg-white shadow px-4 py-5 sm:rounded-lg sm:p-6">
                <div className="md:grid md:grid-cols-3 md:gap-6">
                    <div className="md:col-span-1">
                        <h3 className="text-lg font-medium leading-6 text-gray-900">Subscribers</h3>
                        <p className="mt-1 text-sm text-gray-500">Manage newsletter subscribers.</p>
                    </div>
                    <div className="mt-5 md:mt-0 md:col-span-2">
                        <div className="flex gap-2 mb-4">
                            <input
                                type="email"
                                value={newSubscriber}
                                onChange={(e) => setNewSubscriber(e.target.value)}
                                placeholder="email@example.com"
                                className="shadow-sm focus:ring-indigo-500 focus:border-indigo-500 block w-full sm:text-sm border-gray-300 rounded-md border p-2"
                            />
                            <button onClick={addSubscriber} className="bg-green-600 text-white px-4 py-2 rounded-md hover:bg-green-700">Add</button>
                        </div>
                        <ul className="divide-y divide-gray-200">
                            {subscribers.map((sub) => (
                                <li key={sub.id} className="py-2">
                                    <div className="flex justify-between items-center">
                                        {sub.email}
                                        <button onClick={() => deleteSubscriber(sub.id)} className="text-red-600 hover:text-red-800 text-sm">Delete</button>
                                    </div>
                                </li>
                            ))}
                        </ul>
                    </div>
                </div>
            </div>

            {/* History */}
            <div className="bg-white shadow px-4 py-5 sm:rounded-lg sm:p-6">
                <h3 className="text-lg font-medium leading-6 text-gray-900 mb-4">Recent Activity</h3>
                <div className="flex flex-col">
                    <div className="-my-2 overflow-x-auto sm:-mx-6 lg:-mx-8">
                        <div className="py-2 align-middle inline-block min-w-full sm:px-6 lg:px-8">
                            <div className="shadow overflow-hidden border-b border-gray-200 sm:rounded-lg">
                                <table className="min-w-full divide-y divide-gray-200">
                                    <thead className="bg-gray-50">
                                        <tr>
                                            <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Date</th>
                                            <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Summary Preview</th>
                                            <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Published To</th>
                                        </tr>
                                    </thead>
                                    <tbody className="bg-white divide-y divide-gray-200">
                                        {history.map((item) => (
                                            <tr key={item.id}>
                                                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{new Date(item.created_at).toLocaleString()}</td>
                                                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{item.linkedin_summary}</td>
                                                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                                                    {item.publications.join(", ")}
                                                </td>
                                            </tr>
                                        ))}
                                    </tbody>
                                </table>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
}
