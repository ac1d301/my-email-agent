import React from 'react';
import { Loader2 } from 'lucide-react';

const LoadingSpinner = ({ size = 'md', text = '' }) => {
    const sizeClass = {
        sm: 'w-4 h-4',
        md: 'w-8 h-8',
        lg: 'w-12 h-12',
    }[size];

    return (
        <div className="flex flex-col items-center justify-center p-8">
            <Loader2 className={`${sizeClass} animate-spin text-primary`} />
            {text && <p className="mt-3 text-gray-600">{text}</p>}
        </div>
    );
};

export default LoadingSpinner;
