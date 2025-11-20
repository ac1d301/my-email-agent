import React from 'react';

const CategoryBadge = ({ category }) => {
    const getColorClass = (cat) => {
        const colors = {
            'Important': 'bg-important text-white',
            'To-Do': 'bg-todo text-white',
            'Newsletter': 'bg-newsletter text-gray-800',
            'Spam': 'bg-spam text-white',
        };
        return colors[cat] || 'bg-uncategorized text-gray-800';
    };

    if (!category) return null;

    return (
        <span className={`px-3 py-1 rounded-full text-sm font-semibold ${getColorClass(category)}`}>
            {category}
        </span>
    );
};

export default CategoryBadge;
